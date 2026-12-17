#!/usr/bin/env python3
"""
LASG-graaf: leest alle knooppunten (content/**/index.md met een 'uid') en de
documentatiepagina's, en bouwt één graaf met getypeerde relaties.

Uitvoer:
  data/graph.json    - gelezen door Hugo (site.Data.graph): inkomende relaties,
                       impact, signaleringen
  static/graph.json  - dezelfde graaf voor de browser (Samenhang, Impact,
                       Sveltia-widget)

Exitcode 1 bij fouten (onbekend doel, ongeldige relatie, cyclus) zodat CI faalt.

Gebruik:  python3 -I scripts/lasg_graph.py [--quiet]
Module:   from lasg_graph import load_graph, impact_of
"""
import json
import re
import sys
from collections import defaultdict, deque
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

SECTION_URL = {"register": "la"}
SHORTCODE_RX = re.compile(r'\{\{<\s*(?:eis|eis-ref|node|ref-node)\s+"([A-Z0-9-]+)"\s*>\}\}')
TEXT_UID_RX = re.compile(r"\b(TW-[A-Z]{1,3}-[A-Z]{1,6}-\d{3}|EXT-[A-Z0-9-]+)\b")

# Toegestane 'bestaat_uit'-richting (geheel -> deel)
BESTAAT_UIT = {
    "LA": {"Afspraak", "Eisenbundel", "Eis"},
    "Afspraak": {"Eisenbundel", "Eis"},
    "Eisenbundel": {"Eis"},
}


def read_md(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    _, fm, body = text.split("---", 2)
    return yaml.safe_load(fm) or {}, body


def url_for(path, fm):
    rel = path.relative_to(CONTENT)
    parts = rel.parts
    section = parts[0]
    if fm.get("uid") and len(parts) >= 2:
        slug = fm.get("slug") or fm["uid"].lower()
        return f"/{SECTION_URL.get(section, section)}/{slug}/"
    if rel.name == "_index.md":
        return "/" + "/".join(parts[:-1]) + ("/" if len(parts) > 1 else "")
    return "/" + str(rel.with_suffix("")).replace("\\", "/") + "/"


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def load_vocab():
    return yaml.safe_load((ROOT / "data" / "vocab.yaml").read_text(encoding="utf-8"))


def load_graph():
    vocab = load_vocab()
    reltypes = vocab["relatie"]["terms"]
    nodes, edges, docs, opvolging = {}, [], [], []
    for path in sorted(CONTENT.rglob("*.md")):
        fm, body = read_md(path)
        url = url_for(path, fm)
        if fm.get("uid"):
            uid = fm["uid"]
            nodes[uid] = {
                "uid": uid,
                "title": fm.get("title", uid),
                "knooppunt": fm.get("knooppunt", "LA" if path.parts[-3] == "register" else ""),
                "url": url,
                "status": fm.get("status", ""),
                "versie": str(fm.get("versie", "")),
                "samenvatting": fm.get("samenvatting") or fm.get("omschrijving", ""),
                "beheerder": as_list(fm.get("beheerder")),
                "autorisator": [a.get("naam") for a in as_list(fm.get("autorisator")) if isinstance(a, dict)],
                "rol": as_list(fm.get("rol")),
                "functie": as_list(fm.get("functie")),
                "reikwijdte": fm.get("reikwijdte", ""),
                "vereiste": fm.get("vereiste", ""),
                "file": str(path.relative_to(ROOT)),
            }
            for r in as_list(fm.get("relaties")):
                if isinstance(r, str):  # register-compat: kale UID
                    r = {"type": "verwijst_naar", "doel": r}
                edges.append({
                    "bron": uid, "type": r.get("type"), "doel": r.get("doel"),
                    "versie": str(r["versie"]) if r.get("versie") is not None else "",
                    "toelichting": r.get("toelichting", ""),
                })
            for o in as_list(fm.get("opvolging")):
                opvolging.append(dict(o, uid=uid))
        mentioned = set(SHORTCODE_RX.findall(body))
        if not fm.get("uid"):
            mentioned |= set(TEXT_UID_RX.findall(body))
        docs.append({"title": fm.get("title", path.stem), "url": url, "uid": fm.get("uid", ""),
                     "mentions": sorted(mentioned), "eisen_filter": fm.get("eisen_filter")})

    errors, warnings = [], []
    for e in edges:
        if e["type"] not in reltypes:
            errors.append(f"{e['bron']}: onbekend relatietype '{e['type']}'")
        if e["doel"] not in nodes:
            errors.append(f"{e['bron']}: relatie {e['type']} naar onbekend knooppunt '{e['doel']}'")
        elif e["type"] == "bestaat_uit":
            a, b = nodes[e["bron"]]["knooppunt"], nodes[e["doel"]]["knooppunt"]
            if b not in BESTAAT_UIT.get(a, set()):
                errors.append(f"{e['bron']}: '{a}' mag niet bestaan uit '{b}' ({e['doel']})")

    outgoing, incoming = defaultdict(list), defaultdict(list)
    for e in edges:
        if e["doel"] in nodes:
            outgoing[e["bron"]].append(e)
            incoming[e["doel"]].append(e)

    # cycli in vereist / bestaat_uit
    for t in ("vereist", "bestaat_uit"):
        adj = defaultdict(list)
        for e in edges:
            if e["type"] == t:
                adj[e["bron"]].append(e["doel"])
        state = {}

        def dfs(u, stack):
            state[u] = 1
            for v in adj[u]:
                if state.get(v) == 1:
                    errors.append(f"cyclus in '{t}': {' -> '.join(stack + [u, v])}")
                elif not state.get(v):
                    dfs(v, stack + [u])
            state[u] = 2
        for u in list(adj):
            if not state.get(u):
                dfs(u, [])

    # signaleringen
    def warn(code, uid, tekst, **kw):
        warnings.append(dict(code=code, uid=uid, tekst=tekst, **kw))

    for e in edges:
        d = nodes.get(e["doel"])
        if not d:
            continue
        if e["versie"] and d["versie"] and e["versie"] != d["versie"] and e["type"] in ("bestaat_uit", "vereist", "conform"):
            warn("pin_verouderd", e["bron"],
                 f"{e['bron']} pint {e['doel']} op versie {e['versie']}, actueel is {d['versie']}.",
                 doel=e["doel"], gepind=e["versie"], actueel=d["versie"])
        if d["status"] == "Vervallen" and e["type"] not in ("vervangt", "verwijst_naar"):
            warn("afhankelijk_van_vervallen", e["bron"],
                 f"{e['bron']} heeft een '{e['type']}'-relatie met vervallen {e['doel']}.", doel=e["doel"])
    for uid, n in nodes.items():
        in_la = any(e["type"] == "bestaat_uit" and nodes[e["bron"]]["knooppunt"] == "LA" for e in incoming[uid])
        n["in_la"] = in_la
        if n["knooppunt"] == "Afspraak" and n["reikwijdte"] == "generiek" and not in_la:
            warn("generiek_zonder_la", uid, f"{uid} is generiek maar geen onderdeel van een landelijke afspraak.")
        if n["status"] == "Vervallen" and not any(e["type"] == "vervangt" for e in incoming[uid]):
            warn("vervallen_zonder_opvolger", uid, f"{uid} is vervallen zonder 'vervangt'-relatie vanuit een opvolger.")
        if n["knooppunt"] == "Zorgtoepassing":
            for e in outgoing[uid]:
                d = nodes[e["doel"]]
                if e["type"] == "vereist" and d["knooppunt"] == "Afspraak" and not d.get("in_la"):
                    warn("toepassing_niet_landelijk", uid,
                         f"{uid} is afhankelijk van {e['doel']}, die geen onderdeel is van een landelijke afspraak.",
                         doel=e["doel"])

    # genoemd in (documentatie) + opgenomen in gegenereerde lijsten
    mentions = defaultdict(list)
    for d in docs:
        for uid in d["mentions"] if not d["uid"] else []:
            if uid in nodes:
                mentions[uid].append({"title": d["title"], "url": d["url"]})
        flt = d.get("eisen_filter") or {}
        if flt:
            for uid, n in nodes.items():
                if n["knooppunt"] == "Eis" and all(v in n.get(k, []) or n.get(k) == v for k, v in flt.items()):
                    mentions[uid].append({"title": d["title"] + " (lijst)", "url": d["url"]})

    graph = {
        "gegenereerd": date.today().isoformat(),
        "nodes": nodes,
        "edges": edges,
        "outgoing": outgoing,
        "incoming": incoming,
        "mentions": mentions,
        "warnings": warnings,
        "opvolging": opvolging,
        "relatietypen": reltypes,
    }
    graph["impact"] = {uid: impact_of(graph, uid, "inhoudelijk") for uid in nodes}
    return graph, errors


def impact_of(graph, uid, soort="inhoudelijk"):
    """Wie wordt geraakt als `uid` wijzigt? Volgt de impact-regels uit vocab.relatie."""
    if soort == "redactioneel":
        return []
    rt, edges = graph["relatietypen"], graph["edges"]
    nodes = graph["nodes"]
    seen = {uid: None}
    out = []
    q = deque([(uid, [uid])])
    while q:
        cur, path = q.popleft()
        for e in edges:
            rule = rt.get(e["type"], {})
            imp = rule.get("impact", "geen")
            hit = None
            if imp == "bron" and e["doel"] == cur:
                hit = e["bron"]
            elif imp == "doel" and e["bron"] == cur:
                hit = e["doel"]
            elif imp == "beide1" and cur == uid and uid in (e["bron"], e["doel"]):
                hit = e["doel"] if e["bron"] == uid else e["bron"]
            if not hit or hit in seen or hit not in nodes:
                continue
            seen[hit] = cur
            entry = {
                "uid": hit, "via": cur, "pad": path + [hit], "relatie": e["type"],
                "diepte": len(path), "knooppunt": nodes[hit]["knooppunt"],
                "review": bool(rule.get("review")), "alleen_melden": imp == "beide1",
                "pin": e["versie"] if e["doel"] == cur else "",
                "opvolging": suggest(nodes[hit], e, cur, imp),
            }
            out.append(entry)
            if rule.get("transitief") and imp != "beide1":
                q.append((hit, path + [hit]))
    return out


def suggest(node, e, cur, imp):
    s = []
    k = node["knooppunt"]
    if k == "LA":
        s.append("la_herzien")
    if e["type"] == "afgeleid_van":
        s.append("review_afgeleid")
    if k == "Zorgtoepassing":
        s.append("zorgtoepassing_informeren")
    if k == "Extern" or (imp == "beide1" and k == "Extern"):
        s.append("extern_melden")
    if e["versie"] and e["doel"] == cur:
        s.append("pin_bijwerken")
    return s


def main():
    graph, errors = load_graph()
    data = json.loads(json.dumps(graph, ensure_ascii=False, default=dict))
    (ROOT / "data").mkdir(exist_ok=True)
    for p in (ROOT / "data" / "graph.json", ROOT / "static" / "graph.json"):
        p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    if "--quiet" not in sys.argv:
        print(f"graaf: {len(graph['nodes'])} knooppunten, {len(graph['edges'])} relaties, "
              f"{len(graph['warnings'])} signaleringen, {len(errors)} fouten")
        for w in graph["warnings"]:
            print(f"  ! {w['code']}: {w['tekst']}")
    for err in errors:
        print(f"  FOUT: {err}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
