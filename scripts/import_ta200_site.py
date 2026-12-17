#!/usr/bin/env python3
"""
Import van het volledige Twiin Afsprakenstelsel 2.0.0 (TA200) uit een export
van afsprakenstelsel.twiin.nl (Scroll Sites, .md-variant per pagina).

Invoer: een export-JSON met {pages: {slug: markdown}, tree: {parent: [kinderen]},
        images: {url: dataURL}} (gemaakt via de browser; zie README).

Uitvoer (idempotent, overschrijft):
  content/afsprakenstelsel/<slug>.md   alle pagina's (vlak; boom in front matter)
  content/afsprakenstelsel/_index.md   startpagina (ta200.md)
  data/ta200_tree.json                 paginaboom + volgorde (navigatie)
  static/images/ta200/*                afbeeldingen
  content/eisen/<UID>/index.md         alle eisen (één kaart per UID)
  content/zorgtoepassingen/...         ontbrekende zorgtoepassingen (uit 'Toepassing')
  docs/import-ta200-rapport.md         verschillen tussen dubbele eisen, links, enz.

Wat er gebeurt:
- Interne Scroll-links (…/normatief/ta200/<slug>.md#anker) -> /afsprakenstelsel/<slug>/#anker
  (een render-hook zet het basispad ervoor). Links naar een eis-anker -> /eisen/<uid>/.
- Externe links blijven ongewijzigd.
- Elke eis-tabel in een pagina wordt vervangen door {{< eis "UID" >}} (verwijzing naar het register).
  Komt een eis op meerdere pagina's voor, dan is er één kaart; verschillen staan in het rapport.

Gebruik:  python3 -I scripts/import_ta200_site.py /pad/naar/ta200-export.json
"""
import base64
import hashlib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "content" / "afsprakenstelsel"
EISEN = ROOT / "content" / "eisen"
IMG = ROOT / "static" / "images" / "ta200"
SITE = "https://afsprakenstelsel.twiin.nl"
VERSION = "2.0.0"

ROLES = ["Twiin Organisatie", "Twiin Deelnemer", "GTK Leverancier", "GTK Beheerder", "GTK Ontvanger",
         "GTK Verzender", "EPD Ontvanger", "EPD Verzender", "GTK"]
FUNCTIES = ["Netwerkbeveiliging", "Identificatie", "Authenticatie", "Autorisatie", "Adressering",
            "Toestemming", "Logging", "Routering", "Behandelrelatie", "Localisatie", "Transparantie"]
TOEPASSING = {"BgZ Correspondentie": "TW-ZT-BGZC", "BgZ": "TW-ZT-BGZ"}
# Pagina's die als afspraak-knooppunt bestaan: tekst komt uit de documentatiepagina (één bron)
AFSPRAAK_PAGINA = {
    "10-2-8-generieke-functie-netwerkbeveiliging": "TW-AF-GF-001",
    "10-4-8-netwerk-level-security": "TW-AF-TA-001",
    "10-4-4-tta-logging": "TW-AF-TA-002",
}
EXT_LINKS = [  # url-regex -> (relatietype, doel)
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
# PoC-aannames (handmatig, ter demonstratie; niet vastgesteld)
MANUAL = {
    "TW-F-NB-002": [{"type": "vervangt", "doel": "TW-F-NB-004", "toelichting": "PoC-aanname: de exitstrategie (004, vervallen) is opgenomen in de toelichting van 002."}],
    "TW-F-NB-010": [{"type": "vervangt", "doel": "TW-F-NB-041", "toelichting": "PoC-aanname: 041 (vervallen) is verbreed naar 010 (ook Twiin Deelnemer)."}],
    "TW-F-NB-043": [{"type": "vervangt", "doel": "TW-F-NB-045", "toelichting": "PoC-aanname: 045 (vervallen) verwees al naar 043."}],
    "TW-F-NB-017": [{"type": "afgeleid_van", "doel": "TW-F-NB-005", "toelichting": "PoC-aanname: 2FA voor verhoogde rechten is een specialisatie van MFA."}],
    "TW-F-NB-013": [{"type": "samenhang_met", "doel": "TW-F-NB-005"}, {"type": "samenhang_met", "doel": "TW-F-NB-018"}],
    "TW-F-NB-053": [{"type": "samenhang_met", "doel": "TW-F-NB-017"}],
    "TW-F-NB-054": [{"type": "vereist", "doel": "TW-F-NB-042"}, {"type": "vereist", "doel": "TW-F-NB-044"}],
    "TW-F-NB-025": [{"type": "vereist", "doel": "TW-F-NB-050"}, {"type": "vereist", "doel": "TW-F-NB-051"}],
    "TW-F-NB-014": [{"type": "vereist", "doel": "TW-F-NB-042"}],
    "TW-F-NB-049": [{"type": "afgeleid_van", "doel": "TW-F-NB-048", "toelichting": "PoC-aanname: CRL/OCSP-controle concretiseert de CPS-afspraken."}],
    "TW-F-NB-033": [{"type": "conform", "doel": "EXT-NEN7513", "versie": "2024"}],
}

EIS_TABLE = re.compile(
    r"^\|\s*\*\*(TW-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3})\*\*\s*\|\s*\*\*(.*?)\*\*\s*\|[ \t]*\n"
    r"\|[-| :]+\|[ \t]*\n((?:\|.*\|[ \t]*(?:\n|$))+)", re.M)
INT_LINK = re.compile(r"https?://afsprakenstelsel\.twiin\.nl/normatief/(ta200)(?:/([A-Za-z0-9._\-]+?))?(?:\.md)?(#[^)\s\"]*)?(?=[)\s\"]|$)")


def yq(s):
    return json.dumps(s, ensure_ascii=False)


def anchor(a):
    """Scroll-anker -> Hugo (github-stijl) heading-id."""
    a = unquote(a).lower()
    a = unicodedata.normalize("NFC", a)
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def split_multi(s, vocab):
    rest, out = " " + s + " ", []
    for r in sorted(vocab, key=len, reverse=True):
        while f" {r} " in rest:
            out.append(r)
            rest = rest.replace(f" {r} ", " ", 1)
    return sorted(set(out), key=vocab.index)


def md_cell(s):
    """Tabelcel -> Markdown (bullets op nieuwe regels)."""
    if not s:
        return ""
    s = s.replace("<!-- -->", " ").replace("\\*", "&ast;")
    s = re.sub(r"\s\*\s\*\s", " * ", s)
    s = re.sub(r"(^|\s)\*\s", r"\n* ", s)
    s = s.replace("&ast;", "\\*")
    s = re.sub(r"([^\n])\n\* ", r"\1\n\n* ", s, count=1)
    return s.strip()


def parse_rows(block):
    rows = {}
    for line in block.splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|", 1)]
        if len(c) == 2 and c[0].startswith("**"):
            k = c[0].replace("*", "").strip()
            v = re.sub(r"\s+", " ", c[1]).rstrip("|").strip()
            rows[k] = v
    return rows


class Importer:
    def __init__(self, export):
        self.pages = export["pages"]
        self.tree = export["tree"]
        self.images = export.get("images", {})
        self.panels = export.get("panels", {})          # slug -> [{a: soort, b: [tekst per blok]}]
        self.childpages = set(export.get("childpages", []))
        self.report = defaultdict(list)
        self.img_map = {}
        self.eisen = {}          # uid -> {title, rows, bron, pages:set}
        self.eis_anchor = {}     # (slug, anchor) -> uid
        self.parent, self.order = {}, []
        self.titles = {}
        self.n_panels = 0
        self.n_tables_fixed = 0

    # ---------- boom ----------
    def build_tree(self):
        def walk(node, depth):
            for i, k in enumerate(self.tree.get(node, [])):
                if k in self.parent:
                    continue
                self.parent[k] = node
                self.order.append(k)
                walk(k, depth + 1)
        walk("ta200", 0)
        for s in self.pages:
            if s != "ta200" and s not in self.parent:
                self.parent[s] = "ta200"
                self.order.append(s)
                self.report["Niet in boom"].append(s)
        for s, t in self.pages.items():
            m = re.search(r"^#\s+(.+)$", t, re.M)
            self.titles[s] = m.group(1).strip().replace("\\|", "|") if m else s

    # ---------- afbeeldingen ----------
    def save_images(self):
        IMG.mkdir(parents=True, exist_ok=True)
        for url, data in self.images.items():
            p = urlparse(url)
            name = unquote(p.path.rsplit("/", 1)[-1]).strip()
            name = re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-") or "afbeelding.png"
            h = hashlib.sha1(p.path.encode()).hexdigest()[:8]
            fn = f"{h}-{name}"
            head, b64 = data.split(",", 1)
            (IMG / fn).write_bytes(base64.b64decode(b64))
            self.img_map[url] = f"/images/ta200/{fn}"

    # ---------- eisen ----------
    def collect_eisen(self):
        def prio(slug):  # voorkeursbron: algemene PvE > PvE per rol > eisen-pagina > zorgtoepassing
            if slug.startswith("pve-") and not re.search(r"-(gtk|twiin-deelnemer)$", slug):
                return 0
            if slug.startswith("pve-"):
                return 1
            if slug.startswith("eisen-"):
                return 2
            return 3
        for slug in sorted(self.pages, key=prio):
            for m in EIS_TABLE.finditer(self.pages[slug]):
                uid, title, rows = m.group(1), m.group(2).strip(), parse_rows(m.group(3))
                self.eis_anchor[(slug, anchor(title.replace(" ", "-")))] = uid
                if uid not in self.eisen:
                    self.eisen[uid] = {"title": title, "rows": rows, "bron": slug, "pages": {slug}}
                else:
                    e = self.eisen[uid]
                    e["pages"].add(slug)
                    diff = sorted(k for k in set(e["rows"]) | set(rows) if e["rows"].get(k) != rows.get(k))
                    if diff or title != e["title"]:
                        self.report["Verschillen tussen dubbele eisen"].append(
                            f"`{uid}`: bron `{e['bron']}` vs `{slug}` (velden: {', '.join(diff) or 'titel'})")

    # ---------- links ----------
    def rewrite_links(self, text, slug):
        def repl(m):
            ver, target, frag = m.group(1), m.group(2), m.group(3) or ""
            target = target or "ta200"
            if target not in self.pages:
                self.report["Link naar niet-bestaande pagina in de bron (ongewijzigd gelaten)"].append(f"{slug}: {m.group(0)}")
                return m.group(0)
            a = anchor(frag[1:]) if frag else ""
            if a and (target, a) in self.eis_anchor:
                uid = self.eis_anchor[(target, a)]
                return f"/eisen/{uid.lower()}/"
            path = "/afsprakenstelsel/" if target == "ta200" else f"/afsprakenstelsel/{target}/"
            return path + (f"#{a}" if a else "")
        text = INT_LINK.sub(repl, text)
        for url, local in self.img_map.items():
            text = text.replace(url, local)
        return text

    # ---------- panelen (info/note/warning/success) ----------
    @staticmethod
    def plain(md):
        t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
        t = re.sub(r"^\s*(?:[*+-]|\d+\.)\s+", "", t, flags=re.M)
        t = re.sub(r"^#+\s*", "", t, flags=re.M)
        t = t.replace("\\", "").replace("**", "").replace("`", "")
        t = re.sub(r"(?<!\w)[*_](?!\s)|(?<!\s)[*_](?!\w)", "", t)
        return re.sub(r"\s+", " ", t).strip().lower()

    def wrap_panels(self, text, slug):
        panels = self.panels.get(slug)
        if not panels:
            return text
        blocks = re.split(r"\n{2,}", text)
        plains = [self.plain(b) for b in blocks]
        used = set()
        for pnl in panels:
            want = [self.plain(x) for x in pnl["b"] if self.plain(x)]
            if not want:
                continue
            key = want[0][:60]
            start = next((i for i, pl in enumerate(plains) if i not in used and pl and not blocks[i].lstrip().startswith("|")
                          and (pl.startswith(key) or key.startswith(pl[:60]))), None)
            if start is None:
                # Paneeltekst is in de export aan een alinea vastgeplakt: zoek op woorden en splits de alinea.
                text2 = "\n\n".join(b for b in blocks if b != "")
                span = self.find_span(text2, pnl["b"])
                if span == "tabel":
                    self.report["Paneel in tabelcel (als tekst gelaten)"].append(f"{slug}: {pnl['b'][0][:70]}")
                    continue
                if not span:
                    self.report["Paneel niet teruggevonden"].append(f"{slug}: {pnl['b'][0][:70]}")
                    continue
                a, z = span
                kind = {"info": "INFO", "note": "NOTE", "warning": "WARNING", "success": "SUCCESS"}.get(pnl["a"], "INFO")
                inner = text2[a:z].strip()
                quoted = "\n".join(("> " + ln) if ln.strip() else ">" for ln in inner.split("\n"))
                text2 = text2[:a].rstrip() + f"\n\n> [!{kind}]\n{quoted}\n\n" + text2[z:].lstrip()
                blocks = re.split(r"\n{2,}", text2)
                plains = [self.plain(b) for b in blocks]
                used = {i for i, b in enumerate(blocks) if b.startswith("> [!")}
                self.n_panels += 1
                continue
            joined, end = " ".join(want), start
            while end + 1 < len(blocks) and plains[end + 1] and plains[end + 1][:50] in joined and (end + 1) not in used:
                end += 1
            kind = {"info": "INFO", "note": "NOTE", "warning": "WARNING", "success": "SUCCESS"}.get(pnl["a"], "INFO")
            body = "\n\n".join(blocks[start:end + 1])
            quoted = "\n".join(("> " + ln) if ln.strip() else ">" for ln in body.split("\n"))
            blocks[start] = f"> [!{kind}]\n" + quoted
            for i in range(start + 1, end + 1):
                blocks[i] = ""
            used.update(range(start, end + 1))
            self.n_panels += 1
        return "\n\n".join(b for b in blocks if b != "")

    @staticmethod
    def word_rx(words):
        sep = r"(?:[^\w\n]|\]\([^)]*\)|\n(?!\n))+?"
        return sep.join(re.escape(w) for w in words)

    def find_span(self, text, blocks):
        first = re.findall(r"\w+", blocks[0])[:6]
        last = re.findall(r"\w+", blocks[-1])[-5:]
        if len(first) < 3:
            return None
        m = re.search(self.word_rx(first), text)
        if not m:
            return None
        a = m.start()
        line_start = text.rfind("\n", 0, a) + 1
        if text[line_start:a + 1].lstrip().startswith("|"):
            return "tabel"
        # begin op het begin van een eventueel opmaakteken/lijstitem op dezelfde regel
        while a > 0 and text[a - 1] in "*_[`":
            a -= 1
        z = m.end()
        if len(last) >= 3:
            m2 = re.compile(self.word_rx(last)).search(text, a)
            if m2:
                z = m2.end()
        # tot het einde van de zin/regel
        nl = text.find("\n", z)
        z = len(text) if nl == -1 else nl
        return a, z

    # ---------- tabellen ----------
    @staticmethod
    def cells(line):
        parts = re.split(r"(?<!\\)\|", line.strip())
        return [c.strip() for c in parts[1:-1]] if len(parts) > 2 else [line.strip().strip("|").strip()]

    def fix_tables(self, text):
        """Scroll-export bevat tabellen zonder kop (scheidingsregel bovenaan of onderaan).
        Maak er geldige GFM-tabellen van: kop + scheidingsregel, gelijke kolommen."""
        sep_rx = re.compile(r"^\|[-| :]+\|\s*$")

        def fix(m):
            lines = [l for l in m.group(0).rstrip("\n").split("\n")]
            headerless = bool(sep_rx.match(lines[0]))
            rows = [l for l in lines if not sep_rx.match(l)]
            if not rows:
                return ""
            n = max(len(self.cells(r)) for r in rows)
            if headerless:
                head = [""] * n
                body = rows
            else:
                head = self.cells(rows[0]) + [""] * (n - len(self.cells(rows[0])))
                body = rows[1:]
            out = ["| " + " | ".join(head) + " |", "|" + "---|" * n]
            body = [re.sub(r"\)\s+\[", ") · [", r) for r in body]
            for r in body:
                c = self.cells(r)
                out.append("| " + " | ".join(c + [""] * (n - len(c))) + " |")
            self.n_tables_fixed += int(headerless or not sep_rx.match(lines[1] if len(lines) > 1 else ""))
            return "\n".join(out) + "\n"
        return re.sub(r"(?:^\|.*(?:\n|$))+", fix, text, flags=re.M)

    def child_list(self, text, slug):
        """Vervang de door de Scroll-macro gegenereerde lijst met onderliggende pagina's door {{< child-pages >}}."""
        kids = set(self.tree.get(slug, []))
        found = False

        def repl(m):
            nonlocal found
            targets = re.findall(r"/normatief/ta200/([A-Za-z0-9._\-]+?)\.md\)", m.group(0))
            items = re.findall(r"^\* ", m.group(0), re.M)
            if kids and targets and len(targets) == len(items) and all(t in kids for t in targets):
                found = True
                return "{{< child-pages >}}\n"
            return m.group(0)
        text = re.sub(r"(?:^\* \[[^\n]*\]\([^)\n]*\)[ \t]*(?:\n|$))+", repl, text, flags=re.M)
        if not found and slug in self.childpages:
            text = text.rstrip() + "\n\n{{< child-pages >}}\n"
        return text

    # ---------- pagina's ----------
    def convert_page(self, slug):
        t = self.pages[slug]
        t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
        t = re.sub(r"^#\s+.+\n", "", t, count=1, flags=re.M)
        n = 0

        def eis_repl(m):
            nonlocal n
            n += 1
            return f'{{{{< eis "{m.group(1)}" >}}}}\n'
        t = EIS_TABLE.sub(eis_repl, t)
        t = t.replace("<!-- -->", "")
        t = re.sub(r"\+\+([^+\n]+?)\+\+", r"\1", t)           # Confluence 'ingevoegd' (++tekst++)
        t = re.sub(r"\*{4}([^*\n]+?)\*{4}", r"**\1**", t)       # ****vet**** -> **vet**
        t = re.sub(r"\*\*([^*\n]*?[:;,.)])\*\*(?=\w)", r"**\1** ", t)  # **Actor:**Tekst -> **Actor:** Tekst
        t = self.child_list(t, slug)
        t = self.fix_tables(t)
        t = self.wrap_panels(t, slug)
        t = self.rewrite_links(t, slug)
        # compacte tabellen
        out = []
        for line in t.splitlines():
            if line.lstrip().startswith("|"):
                line = re.sub(r" {2,}", " ", line)
                line = re.sub(r"-{3,}", "---", line)
            out.append(line.rstrip())
        t = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"
        return t, n

    def write_pages(self):
        DOCS.mkdir(parents=True, exist_ok=True)
        for f in DOCS.glob("*.md"):
            f.unlink()
        children = defaultdict(list)
        for s in self.order:
            children[self.parent[s]].append(s)
        seq = ["ta200"] + self.order
        stats = []
        for i, slug in enumerate(seq):
            body, n = self.convert_page(slug)
            anc, p = [], self.parent.get(slug)
            while p and p != "ta200":
                anc.insert(0, p)
                p = self.parent.get(p)
            fm = {
                "title": self.titles[slug],
                "slug_ta": slug,
                "weight": i,
                "parent": self.parent.get(slug, ""),
                "ancestors": anc,
                "prev": seq[i - 1] if i > 0 else "",
                "next": seq[i + 1] if i + 1 < len(seq) else "",
                "bron": f"{SITE}/normatief/ta200.md" if slug == "ta200" else f"{SITE}/normatief/ta200/{slug}.md",
                "stelselversie": VERSION,
            }
            if slug in AFSPRAAK_PAGINA:
                fm["afspraak"] = AFSPRAAK_PAGINA[slug]
            if n:
                fm["eisen_aantal"] = n
            lines = ["---"] + [f"{k}: {yq(v)}" for k, v in fm.items()] + ["---", ""]
            name = "_index.md" if slug == "ta200" else f"{slug}.md"
            (DOCS / name).write_text("\n".join(lines) + body, encoding="utf-8")
            stats.append(n)
        tree = {"root": "ta200", "children": {k: v for k, v in children.items()},
                "titles": self.titles}
        (ROOT / "data" / "ta200_tree.json").write_text(json.dumps(tree, ensure_ascii=False, indent=1), encoding="utf-8")
        return len(seq), sum(stats)

    def eis_relations(self, uid, rows):
        rels, seen = [], set()

        def add(t, d, **kw):
            if (t, d) in seen or d == uid:
                return
            seen.add((t, d))
            rels.append(dict(type=t, doel=d, **kw))
        text = " ".join(rows.get(k, "") for k in ("Omschrijving", "Toelichting", "Referenties"))
        for u in re.findall(r"\[(TW-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3})\]", text):
            if u in self.eisen:
                add("verwijst_naar", u)
        ref = rows.get("Referenties", "")
        m = re.search(r"NEN\s?7510-1:2024\s+((?:A\.\d+\.\d+(?:,\s*)?)+)", ref)
        if m:
            add("conform", "EXT-NEN7510-1", versie="2024", toelichting="Controls " + m.group(1).strip(" ,"))
        for url in re.findall(r"\]\(([^)]+)\)", ref):
            for rx, t, d in EXT_LINKS:
                if re.search(rx, url, re.I):
                    add(t, d)
        for r in MANUAL.get(uid, []):
            add(r["type"], r["doel"], **{k: v for k, v in r.items() if k not in ("type", "doel")})
        for name in [x for x in TOEPASSING if re.search(rf"(^|\s){re.escape(x)}($|\s)", rows.get("Toepassing", ""))]:
            if name == "BgZ" and "BgZ Correspondentie" in rows.get("Toepassing", "") and rows.get("Toepassing", "").count("BgZ") == 1:
                continue
            add("geldt_voor", TOEPASSING[name])
        sterker = {r["doel"] for r in rels if r["type"] != "verwijst_naar"}
        return [r for r in rels if not (r["type"] == "verwijst_naar" and r["doel"] in sterker)]

    def write_eisen(self):
        EISEN.mkdir(parents=True, exist_ok=True)
        for uid, e in sorted(self.eisen.items()):
            rows = e["rows"]
            rows = {k: self.rewrite_links(v, e["bron"]) for k, v in rows.items()}
            rol = split_multi(rows.get("Rol", ""), ROLES)
            actor = split_multi(rows.get("Actor", ""), ROLES)
            functie = split_multi(rows.get("Functie", ""), FUNCTIES)
            toep = [x for x in TOEPASSING if re.search(rf"(^|\s){re.escape(x)}($|\s)", rows.get("Toepassing", ""))]
            if "BgZ Correspondentie" in toep and rows.get("Toepassing", "").count("BgZ") == 1:
                toep = ["BgZ Correspondentie"]
            refs = []
            for title, url in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", rows.get("Referenties", "")):
                if re.search(r"TW-[A-Z0-9-]+-\d{3}", title) or any(re.search(rx, url, re.I) for rx, _, _ in EXT_LINKS):
                    continue
                refs.append({"titel": title.replace("\\|", "|").replace("\\ ", "| "), "link": url})
            rels = self.eis_relations(uid, rows)
            fm = [
                "---",
                f"title: {yq(e['title'])}",
                f"uid: {yq(uid)}",
                'knooppunt: "Eis"',
                f"slug: {yq(uid.lower())}",
                f"status: {yq(rows.get('Status', 'Draft'))}",
                f"vereiste: {yq(rows.get('Vereiste', ''))}",
                f"omschrijving: {yq(md_cell(rows.get('Omschrijving', '')))}",
                f"functie: {json.dumps(functie, ensure_ascii=False)}",
                f"rol: {json.dumps(rol, ensure_ascii=False)}",
                f"actor: {json.dumps(actor, ensure_ascii=False)}",
                f"toepassing: {json.dumps(toep, ensure_ascii=False)}",
            ]
            if rows.get("Patroon"):
                fm.append(f"patroon: {json.dumps([rows['Patroon']], ensure_ascii=False)}")
            if rows.get("Implicatie bij toepassing"):
                fm.append(f"implicatie: {yq(md_cell(rows['Implicatie bij toepassing']))}")
            fm += [
                f"toetsingscategorie: {yq(rows.get('Toetsingscategorie', ''))}",
                f"toetsingsvorm: {yq(rows.get('Toetsingsvorm', ''))}",
                f"niveau: {yq(rows.get('Niveau', ''))}",
                f'ingang_stelselversie: "{VERSION}"',
                'versie: "1.0"',
                'beheerder: ["Twiin"]',
                f"bron: {yq(f'{SITE}/normatief/ta200/{e['bron']}.md')}",
                f"opgenomen_in: {json.dumps(sorted(e['pages']), ensure_ascii=False)}",
            ]
            if refs:
                fm.append("referenties:")
                fm += [f"  - {{ titel: {yq(r['titel'])}, link: {yq(r['link'])} }}" for r in refs]
            fm.append("relaties:" if rels else "relaties: []")
            for r in rels:
                extra = "".join(f", {k}: {yq(v)}" for k, v in r.items() if k not in ("type", "doel"))
                fm.append(f"  - {{ type: {r['type']}, doel: {r['doel']}{extra} }}")
            fm += ['wijzigingssoort: "redactioneel"', "opvolging: []", "---", ""]
            body = md_cell(rows.get("Toelichting", ""))
            d = EISEN / uid
            d.mkdir(exist_ok=True)
            (d / "index.md").write_text("\n".join(fm) + (body + "\n" if body else ""), encoding="utf-8")

    def write_report(self, npages, ntables):
        out = ["# Importrapport TA200 → LASG", "",
               f"- Pagina's: {npages}", f"- Afbeeldingen: {len(self.img_map)}",
               f"- Eis-tabellen vervangen door verwijzingen: {ntables}",
               f"- Unieke eisen in het register: {len(self.eisen)}",
               f"- Tabellen zonder kop gerepareerd: {self.n_tables_fixed}",
               f"- Panelen (info/note/warning/success) teruggezet: {self.n_panels} van {sum(len(v) for v in self.panels.values())}", "",
               "Bij dubbele eisen is de bron gekozen in deze volgorde: algemene PvE-pagina > PvE per rol > eisen-pagina > zorgtoepassing.", ""]
        for k, v in self.report.items():
            out += [f"## {k} ({len(v)})", ""] + [f"- {x}" for x in v] + [""]
        att = sorted(set(re.findall(r"https://afsprakenstelsel\.twiin\.nl/__attachments/[^)\s]+", "\n".join(self.pages.values()))) - set(self.images))
        if att:
            out += [f"## Bijlagen (geen afbeelding), link naar bron behouden ({len(att)})", ""] + [f"- {a}" for a in att] + [""]
        (ROOT / "docs").mkdir(exist_ok=True)
        (ROOT / "docs" / "import-ta200-rapport.md").write_text("\n".join(out), encoding="utf-8")

    def run(self):
        self.build_tree()
        self.save_images()
        self.collect_eisen()
        npages, ntables = self.write_pages()
        self.write_eisen()
        self.write_report(npages, ntables)
        print(f"{npages} pagina's, {len(self.img_map)} afbeeldingen, {len(self.eisen)} eisen, "
              f"{ntables} eis-tabellen vervangen; rapport: docs/import-ta200-rapport.md")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    Importer(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))).run()
