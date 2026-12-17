#!/usr/bin/env python3
"""
Eenmalige import (PoC): zet de uit TA200 (afsprakenstelsel.twiin.nl/normatief/ta200/*.md)
geparste eisen om naar Hugo page bundles in content/eisen/<UID>/index.md.

Bron: src/eisen-*.json (geparst uit pve-netwerkbeveiliging.md, release 2.0.0).
- Tabelvelden worden front matter.
- 'Toelichting' wordt de body (Markdown).
- Verwijzingen in de tekst/referenties worden getypeerde 'relaties':
    * [TW-F-NB-xxx](...)            -> verwijst_naar (in tekst: shortcode eis-ref)
    * NEN 7510-1:2024 A.x.y          -> conform EXT-NEN7510-1 (controls als toelichting)
    * 10.4.8 / 10.2.8 / 10.4.4       -> verwijst_naar afspraak-knooppunt
    * RFC8705, NCSC TLS, CPS, MedMij -> conform / samenhang_met extern knooppunt
- 'Toepassing: BgZ Correspondentie' -> geldt_voor TW-ZT-BGZC
Daarnaast een klein aantal handmatige relaties (PoC-aannames, gemarkeerd).

Gebruik:  python3 -I scripts/import_ta200.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "content" / "eisen"

ROLES = ["Twiin Organisatie", "Twiin Deelnemer", "GTK Leverancier", "GTK Beheerder",
         "GTK Ontvanger", "GTK Verzender", "GTK"]
ACTORS = {"GTK Ontvanger", "GTK Verzender"}

LINK_MAP = [  # (regex op url of titel, relatietype, doel)
    (r"10-4-8-netwerk-level-security", "verwijst_naar", "TW-AF-TA-001"),
    (r"10-2-8-generieke-functie-netwerkbeveiliging", "verwijst_naar", "TW-AF-GF-001"),
    (r"10-4-4-tta-logging", "verwijst_naar", "TW-AF-TA-002"),
    (r"rfc8705", "conform", "EXT-RFC8705"),
    (r"rfc5452", "conform", "EXT-RFC5452"),
    (r"ncsc\.nl/transport-layer-security", "conform", "EXT-NCSC-TLS"),
    (r"cps\.pkioverheid\.nl", "conform", "EXT-PKIO-CPS"),
    (r"zorgcsp\.nl", "conform", "EXT-UZI-CPS"),
    (r"medmij\.nl", "samenhang_met", "EXT-MEDMIJ-CORE"),
]

# PoC-aannames: handmatig toegevoegde relaties om bundels/afleidingen te demonstreren.
MANUAL = {
    "TW-F-NB-002": [{"type": "vervangt", "doel": "TW-F-NB-004",
                     "toelichting": "PoC-aanname: de exitstrategie (004, vervallen) is opgenomen in de toelichting van 002."}],
    "TW-F-NB-010": [{"type": "vervangt", "doel": "TW-F-NB-041",
                     "toelichting": "PoC-aanname: 041 (vervallen) is verbreed naar 010 (ook Twiin Deelnemer)."}],
    "TW-F-NB-043": [{"type": "vervangt", "doel": "TW-F-NB-045",
                     "toelichting": "PoC-aanname: 045 (vervallen) verwees al naar 043."}],
    "TW-F-NB-017": [{"type": "afgeleid_van", "doel": "TW-F-NB-005",
                     "toelichting": "PoC-aanname: 2FA voor verhoogde rechten is een specialisatie van MFA."}],
    "TW-F-NB-013": [{"type": "samenhang_met", "doel": "TW-F-NB-005"},
                    {"type": "samenhang_met", "doel": "TW-F-NB-018"}],
    "TW-F-NB-053": [{"type": "samenhang_met", "doel": "TW-F-NB-017"}],
    "TW-F-NB-054": [{"type": "vereist", "doel": "TW-F-NB-042"}, {"type": "vereist", "doel": "TW-F-NB-044"}],
    "TW-F-NB-025": [{"type": "vereist", "doel": "TW-F-NB-050"}, {"type": "vereist", "doel": "TW-F-NB-051"}],
    "TW-F-NB-014": [{"type": "vereist", "doel": "TW-F-NB-042"}],
    "TW-F-NB-049": [{"type": "afgeleid_van", "doel": "TW-F-NB-048",
                     "toelichting": "PoC-aanname: CRL/OCSP-controle concretiseert de CPS-afspraken."}],
    "TW-F-NB-033": [{"type": "conform", "doel": "EXT-NEN7513", "versie": "2024"}],
}


def split_roles(s):
    rol, actor = s, ""
    if "**Actor**" in s:
        rol, actor = [x.strip() for x in s.split("**Actor**", 1)]
    found_rol, found_actor = [], []
    for part, bucket in ((rol, found_rol), (actor, found_actor)):
        rest = " " + part + " "
        for r in ROLES:
            while f" {r} " in rest:
                bucket.append(r)
                rest = rest.replace(f" {r} ", " ", 1)
    found_rol = [r for r in found_rol if r not in ACTORS] + [r for r in found_rol if r in ACTORS and not actor]
    return sorted(set(found_rol), key=ROLES.index), sorted(set(found_actor), key=ROLES.index)


def md_text(s):
    """Tabelcel-tekst -> Markdown: bullets op nieuwe regels, eis-links -> shortcode."""
    if not s:
        return ""
    s = s.replace("<!-- -->", " ")
    s = re.sub(r"\[(TW-F-NB-\d{3})\]\([^)]*\)", r'{{< eis-ref "\1" >}}', s)
    s = s.replace("\\*", "&ast;")
    s = re.sub(r"\s\*\s\*\s", " * ", s)
    s = re.sub(r"(^|\s)\*\s", r"\n* ", s)
    s = s.replace("&ast;", "\\*")
    # zet een lege regel vóór de eerste bullet
    s = re.sub(r"([^\n])\n\* ", r"\1\n\n* ", s, count=1)
    return s.strip()


def yq(s):
    return json.dumps(s, ensure_ascii=False)


def relations_for(e):
    rels, seen = [], set()

    def add(t, d, **kw):
        key = (t, d)
        if key in seen or d == e["uid"]:
            return
        seen.add(key)
        rels.append(dict(type=t, doel=d, **kw))

    text = " ".join(e.get(k, "") for k in ("omschrijving", "toelichting", "referenties"))
    for uid in re.findall(r"\[(TW-F-NB-\d{3})\]", text):
        add("verwijst_naar", uid)
    ref = e.get("referenties", "")
    m = re.search(r"NEN\s?7510-1:2024\s+((?:A\.\d+\.\d+(?:,\s*)?)+)", ref)
    if m:
        add("conform", "EXT-NEN7510-1", versie="2024", toelichting="Controls " + m.group(1).strip(" ,"))
    for url_or_title in re.findall(r"\]\(([^)]+)\)", ref):
        for rx, t, d in LINK_MAP:
            if re.search(rx, url_or_title, re.I):
                add(t, d)
    for r in MANUAL.get(e["uid"], []):
        add(r["type"], r["doel"], **{k: v for k, v in r.items() if k not in ("type", "doel")})
    if e.get("toepassing") == "BgZ Correspondentie":
        add("geldt_voor", "TW-ZT-BGZC")
    sterker = {r["doel"] for r in rels if r["type"] != "verwijst_naar"}
    return [r for r in rels if not (r["type"] == "verwijst_naar" and r["doel"] in sterker)]


def extra_refs(ref):
    """Links die geen knooppunt opleveren blijven als losse referentie bestaan."""
    out = []
    for title, url in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", ref or ""):
        if re.search(r"TW-F-NB-\d{3}", title):
            continue
        if any(re.search(rx, url, re.I) for rx, _, _ in LINK_MAP):
            continue
        out.append({"titel": title.replace("\\ ", "| ").replace("\\|", "|"), "link": url})
    return out


def main():
    eisen = []
    for f in sorted(SRC.glob("eisen-*.json")):
        eisen += json.loads(f.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    for e in eisen:
        uid = e["uid"]
        rol, actor = split_roles(e.get("rol", ""))
        rels = relations_for(e)
        lines = ["---",
                 f"title: {yq(e['title'])}",
                 f"uid: {yq(uid)}",
                 "knooppunt: \"Eis\"",
                 f"slug: {yq(uid.lower())}",
                 f"status: {yq(e.get('status', 'Draft'))}",
                 f"vereiste: {yq(e.get('vereiste', ''))}",
                 f"omschrijving: {yq(md_text(e.get('omschrijving', '')))}",
                 f"functie: [{yq(e.get('functie', ''))}]",
                 f"rol: {json.dumps(rol, ensure_ascii=False)}",
                 f"actor: {json.dumps(actor, ensure_ascii=False)}",
                 f"toepassing: [{yq(e.get('toepassing', ''))}]",
                 f"toetsingscategorie: {yq(e.get('toetsingscategorie', ''))}",
                 f"toetsingsvorm: {yq(e.get('toetsingsvorm', ''))}",
                 f"niveau: {yq(e.get('niveau', ''))}",
                 "ingang_stelselversie: \"2.0.0\"",
                 "versie: \"1.0\"",
                 "beheerder: [\"Twiin\"]",
                 "bron: \"https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-netwerkbeveiliging.md\""]
        refs = extra_refs(e.get("referenties", ""))
        if refs:
            lines.append("referenties:")
            for r in refs:
                lines.append(f"  - {{ titel: {yq(r['titel'])}, link: {yq(r['link'])} }}")
        lines.append("relaties:" if rels else "relaties: []")
        for r in rels:
            extra = "".join(f", {k}: {yq(v)}" for k, v in r.items() if k not in ("type", "doel"))
            lines.append(f"  - {{ type: {r['type']}, doel: {r['doel']}{extra} }}")
        lines.append("wijzigingssoort: \"redactioneel\"")
        lines.append("opvolging: []")
        lines.append("---")
        body = md_text(e.get("toelichting", ""))
        d = OUT / uid
        d.mkdir(exist_ok=True)
        (d / "index.md").write_text("\n".join(lines) + "\n\n" + (body + "\n" if body else ""), encoding="utf-8")
    print(f"{len(eisen)} eisen geschreven naar {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
