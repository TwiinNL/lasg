#!/usr/bin/env python3
"""Genereert static/admin/config.yml uit cms/config.template.yml + data/vocab.yaml.
Placeholders {{vocab:<naam>}} worden vervangen door de codes van die vocabulaire,
zodat keuzelijsten in het CMS altijd gelijk lopen met de site (één bron)."""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
vocab = yaml.safe_load((ROOT / "data" / "vocab.yaml").read_text(encoding="utf-8"))
tpl = (ROOT / "cms" / "config.template.yml").read_text(encoding="utf-8")


class NoAlias(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


def repl(m):
    name = m.group(1)
    return json.dumps(list(vocab[name]["terms"].keys()), ensure_ascii=False)


out = re.sub(r"\{\{vocab:([a-z_]+)\}\}", repl, tpl)
cfg = yaml.safe_load(out)  # valideert en lost YAML-ankers op
for k in [k for k in cfg if k.startswith("_")]:  # hulp-ankers niet meesturen naar het CMS
    del cfg[k]
header = "# GEGENEREERD door scripts/gen_cms_config.py uit cms/config.template.yml + data/vocab.yaml. Niet handmatig bewerken.\n"
(ROOT / "static" / "admin" / "config.yml").write_text(
    header + yaml.dump(cfg, Dumper=NoAlias, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
print("static/admin/config.yml gegenereerd")
