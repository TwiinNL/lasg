#!/usr/bin/env python3
"""Maakt GitHub-issues aan voor vastgelegde opvolgacties (veld 'opvolging') die nog
geen issue hebben. Ontdubbelt op een marker in de titel. Vereist de gh-CLI en GH_TOKEN.

  python3 -I scripts/opvolging_issues.py [--dry-run]
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lasg_graph import load_graph  # noqa: E402

LABELS = {"la_herzien": "LA herzien", "review_afgeleid": "Review afgeleide", "zorgtoepassing_informeren": "Zorgtoepassing informeren",
          "extern_melden": "Extern melden", "pin_bijwerken": "Versie-pin bijwerken", "releasenotes": "Releasenotes"}


def main():
    dry = "--dry-run" in sys.argv
    graph, _ = load_graph()
    existing = set()
    if not dry:
        out = subprocess.run(["gh", "issue", "list", "--label", "opvolging", "--state", "all", "--limit", "500", "--json", "title"],
                             capture_output=True, text=True, check=True).stdout
        existing = {i["title"] for i in json.loads(out)}
    for o in graph["opvolging"]:
        if o.get("status") == "gereed":
            continue
        title = f"[LASG] {LABELS.get(o.get('type'), o.get('type'))}: {o.get('doel') or o['uid']} (n.a.v. {o['uid']})"
        if title in existing:
            continue
        n = graph["nodes"].get(o.get("doel") or o["uid"], {})
        body = (f"Opvolging vastgelegd bij wijziging van `{o['uid']}`.\n\n"
                f"- Actie: {LABELS.get(o.get('type'), o.get('type'))}\n- Betreft: `{o.get('doel', '')}` {n.get('title', '')}\n"
                f"- Eigenaar: {o.get('eigenaar') or '-'}\n- Deadline: {o.get('deadline') or '-'}\n\n"
                f"Bekijk de impact: /impact/?uid={o['uid']}")
        if dry:
            print("ZOU AANMAKEN:", title)
            continue
        subprocess.run(["gh", "issue", "create", "--title", title, "--body", body, "--label", "opvolging"], check=True)
        print("aangemaakt:", title)


if __name__ == "__main__":
    main()
