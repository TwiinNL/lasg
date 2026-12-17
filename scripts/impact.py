#!/usr/bin/env python3
"""
Impactanalyse voor een wijziging (PR) of één knooppunt.

  python3 -I scripts/impact.py --base origin/main         # gewijzigde bestanden t.o.v. base
  python3 -I scripts/impact.py --uid TW-F-NB-042 --soort inhoudelijk

Uitvoer: Markdown-rapport (PR-commentaar) op stdout.
Exitcode 2 als een inhoudelijke/brekende wijziging met impact geen opvolging heeft
(gebruik als status check; te overrulen met het label 'impact-akkoord').
"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lasg_graph import ROOT, impact_of, load_graph, read_md  # noqa: E402

OPV = {"la_herzien": "LA herzien (vaststelling)", "review_afgeleid": "Afgeleide reviewen",
       "zorgtoepassing_informeren": "Zorgtoepassing informeren", "extern_melden": "Extern melden",
       "pin_bijwerken": "Versie-pin bijwerken", "releasenotes": "Releasenotes"}


def changed_uids(base):
    out = subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD", "--", "content"],
                         capture_output=True, text=True, cwd=ROOT, check=True).stdout.split()
    res = []
    for f in out:
        p = ROOT / f
        if p.exists() and p.suffix == ".md":
            fm, _ = read_md(p)
            if fm.get("uid"):
                res.append((fm["uid"], fm.get("wijzigingssoort", "inhoudelijk"), fm.get("opvolging") or []))
    return res


def report(graph, changes):
    nodes = graph["nodes"]
    lines = ["## Impactanalyse (LASG)", ""]
    missing = []
    for uid, soort, opv in changes:
        n = nodes.get(uid, {"title": uid})
        items = impact_of(graph, uid, soort)
        lines.append(f"### `{uid}` {n['title']} · *{soort}*")
        if not items:
            lines.append("Geen doorwerking naar andere knooppunten." if soort != "redactioneel"
                         else "Redactioneel: geen doorwerking.")
        else:
            lines += ["", "| Geraakt | Type | Pad | Voorgestelde opvolging |", "|---|---|---|---|"]
            sugg = set()
            for i in items:
                t = nodes[i["uid"]]
                sugg |= {(o, i["uid"]) for o in i["opvolging"]}
                lines.append(f"| `{i['uid']}` {t['title']} | {t['knooppunt']} | {' → '.join(i['pad'])} | "
                             f"{', '.join(OPV.get(o, o) for o in i['opvolging']) or '-'} |")
            inform = sorted({b for i in items for b in nodes[i['uid']]['beheerder'] + nodes[i['uid']]['autorisator']})
            rollen = sorted({r for u in [uid] + [i['uid'] for i in items] for r in nodes[u]['rol']})
            lines += ["", f"**Informeren:** {', '.join(inform) or '-'} · **Rollen:** {', '.join(rollen) or '-'}"]
            vastgelegd = {(o.get("type"), o.get("doel")) for o in opv}
            open_ = sorted(s for s in sugg if s not in vastgelegd)
            if opv:
                lines.append(f"**Vastgelegde opvolging:** {len(opv)} actie(s).")
            if open_:
                lines.append("**Nog niet vastgelegd:** " + "; ".join(f"{OPV.get(o, o)} → `{d}`" for o, d in open_))
            if soort in ("inhoudelijk", "brekend") and not opv:
                missing.append(uid)
        lines.append("")
    rel = [w for w in graph["warnings"] if any(w["uid"] == c[0] or w.get("doel") == c[0] for c in changes)]
    if rel:
        lines += ["### Signaleringen", *[f"- ⚠ {w['tekst']}" for w in rel], ""]
    if missing:
        lines.append(f"> ❗ Inhoudelijke wijziging met impact zonder opvolging: {', '.join(missing)}. "
                     "Leg opvolging vast in het CMS of voeg het label `impact-akkoord` toe.")
    return "\n".join(lines), missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base")
    ap.add_argument("--uid")
    ap.add_argument("--soort", default="inhoudelijk")
    a = ap.parse_args()
    graph, errors = load_graph()
    if errors:
        print("## Impactanalyse (LASG)\n\n❌ Graaf bevat fouten:\n" + "\n".join(f"- {e}" for e in errors))
        return 1
    changes = [(a.uid, a.soort, [])] if a.uid else changed_uids(a.base or "origin/main")
    if not changes:
        print("## Impactanalyse (LASG)\n\nGeen gewijzigde knooppunten.")
        return 0
    text, missing = report(graph, changes)
    print(text)
    return 2 if missing and not a.uid else 0


if __name__ == "__main__":
    sys.exit(main())
