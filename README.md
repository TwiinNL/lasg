# LASG: Landelijk afsprakenstelsel in één bron (PoC, draft)

Proof of concept: de **tekst van het afsprakenstelsel**, **eisen als register-kaarten**, **(landelijke) afspraken**, **zorgtoepassingen** en **externe standaarden** in één Hugo-site. Alles hangt aan elkaar met **getypeerde relaties**. Er zijn **impactanalyse**, **zoeken/filteren met Pagefind** en een **visuele editor (Sveltia CMS)**.

> Status: **draft / PoC**. Data is een selectie uit [TA200](https://afsprakenstelsel.twiin.nl/normatief/ta200) (release 2.0.0). Relaties met de toelichting *PoC-aanname* zijn ter demonstratie toegevoegd en **niet vastgesteld**. Vormgeving en elementen komen uit [TwiinNL/register](https://github.com/TwiinNL/register).

## Wat laat de PoC zien?

| Vraag | Waar in de PoC |
|---|---|
| Eisen als register-achtige kaarten, met permalink en `.md`-variant | `/eisen/tw-f-nb-042/` (+ `index.md`) |
| Lijsten **dynamisch uit de index** in plaats van platte pagina's | `content/afsprakenstelsel/pve-netwerkbeveiliging.md` (`eisen_filter`) en shortcode `{{< eisen … >}}` |
| Vanuit de tekst naar eisen/knooppunten verwijzen; de build faalt bij een onbekend ID | `{{< eis-ref "TW-F-NB-043" >}}`, `{{< eis "…" >}}`, `{{< node "…" >}}` |
| Landelijke afspraak (samengesteld) ≠ afspraak (bouwsteen) | `/la/tw-la-ta-001/` bestaat uit `TW-AF-GF-001`, `TW-AF-TA-001`, `TW-EB-NB-DNSSEC`, met versie-pins |
| Bundels, afgeleide en samenhangende eisen | `TW-EB-NB-TLS`, `TW-F-NB-017 afgeleid_van 005`, `054 vereist 042/044` |
| Zorgtoepassing met afhankelijkheden (trust framework, TA's, eisen, extern) | `/zorgtoepassingen/tw-zt-bgzc/` |
| Externe afhankelijkheden en andere stelsels | `/extern/` (o.a. NEN 7510, NCSC-TLS, MedMij Core) |
| Wat raakt een wijziging, en wie informeer je? | `/impact/?uid=TW-F-NB-042`, PR-commentaar via CI |
| Signaleringen | verouderde versie-pin, generieke afspraak zonder LA, toepassing afhankelijk van een niet-landelijke afspraak |
| Facet-zoeken over alles | `/verkenner/?filter=type:Eis&filter=rol:GTK` |
| Visueel netwerk | `/samenhang/` |
| Bewerken voor niet-technici + impact in de editor | `/admin/` (Sveltia CMS + impactpaneel in het voorbeeldvenster) |

## Model

Knooppunttypen (`knooppunt`): **LA** (landelijke afspraak) · **Afspraak** (TA, generieke functie, patroon, specificatie) · **Eisenbundel** · **Eis** · **Zorgtoepassing** · **Extern**.

Relaties worden **één keer opgeslagen, op het afhankelijke item (bron)**:

```yaml
relaties:
  - { type: bestaat_uit, doel: TW-AF-TA-001, versie: "2.0.0" }
  - { type: conform, doel: EXT-NCSC-TLS, versie: "2025-05" }
```

| type | omgekeerd (berekend) | RDF | impact |
|---|---|---|---|
| `bestaat_uit` | onderdeel van | `dcterms:hasPart` | geheel geraakt bij wijziging van een deel (transitief) |
| `vereist` | vereist door | `dcterms:requires` | afhankelijke geraakt (transitief) |
| `afgeleid_van` | bron voor | `prov:wasDerivedFrom` | afgeleide geraakt en moet worden gereviewd |
| `conform` | gebruikt door | `dcterms:conformsTo` | gebruiker geraakt bij een nieuwe versie van de standaard |
| `geldt_voor` | omvat eis | `las:geldtVoor` | zorgtoepassing geraakt bij wijziging van de eis |
| `vervangt` | vervangen door | `dcterms:replaces` | migratie |
| `samenhang_met` | samenhang met | `skos:related` | alleen melden, één stap |
| `verwijst_naar` | genoemd in | `dcterms:references` | informatief |

De regels staan in `data/vocab.yaml` (`relatie`). Daar staan ook alle andere keuzelijsten; het CMS gebruikt dezelfde bron.

## Structuur

```
content/
  afsprakenstelsel/   tekst (selectie TA200), verwijst naar knooppunten
  eisen/<UID>/        53 eisen uit PvE Netwerkbeveiliging (gegenereerd met scripts/import_ta200.py)
  afspraken/<UID>/    10.2.8, 10.4.8, 10.4.4 als afspraak-knooppunten
  bundels/<UID>/      eisenbundels
  register/<UID>/     landelijke afspraken (TW-LA-*)
  zorgtoepassingen/   BgZ Correspondentie
  extern/             normen, RFC's, informatiestandaarden, andere stelsels
data/vocab.yaml       vocabulaires + relatietypen (één bron)
scripts/
  import_ta200.py     TA200-tabellen -> eis-bundles (src/eisen-*.json)
  lasg_graph.py       bouwt data/graph.json + static/graph.json, signaleringen, faalt bij fouten
  impact.py           impactrapport (PR of één UID)
  opvolging_issues.py opvolgacties -> GitHub-issues
  gen_cms_config.py   static/admin/config.yml uit cms/config.template.yml + vocab
static/admin/         Sveltia CMS + impact-preview.js
.github/workflows/    deploy.yml (main -> /, concept -> /concept/), impact.yml
```

## Lokaal draaien

```bash
pip install pyyaml           # + Hugo (extended) en Pagefind
./scripts/build.sh local
python3 -m http.server 8088 --directory public
```

Werk je met `hugo server`? Draai dan eerst `python3 -I scripts/lasg_graph.py` en `python3 -I scripts/gen_cms_config.py`.

Impact van een knooppunt in de terminal:

```bash
python3 -I scripts/impact.py --uid TW-AF-TA-001 --soort brekend
```

## Werkproces (voorstel)

1. Redacteuren bewerken in **Sveltia CMS** (`/admin/`). Wijzigingen landen op de branch **`concept`**; die wordt gepubliceerd op `/concept/`.
2. In het voorbeeldvenster toont het **impactpaneel** wat afhankelijk is en wat een *inhoudelijke* of *brekende* wijziging raakt. Het stelt opvolgacties voor, die de redacteur in het veld **Opvolging** vastlegt.
3. Een **PR `concept` → `main`** is de review/vaststelling. CI plaatst het impactrapport als commentaar en blokkeert als er bij een inhoudelijke wijziging met impact geen opvolging is (te overrulen met het label `impact-akkoord`).
4. Na merge maakt CI **issues** van de opvolgacties. Status en signaleringen staan op `/impact/`.

## Bekende beperkingen van de PoC

- **Sveltia CMS**: GitHub-login vereist een OAuth-helper (bv. `sveltia-cms-auth`) of een persoonlijk token. Lokaal kan *Work with Local Repository* (Chromium). Een editorial workflow ontbreekt in Sveltia; daarom de `concept`-branch + PR. Het impactpaneel gebruikt `CMS.registerPreviewTemplate` met `CMS.React` en is **experimenteel**; de fallback is `/impact/?uid=…`. Het veld `doel` is een tekstveld met patroon (een relatiewidget kan maar naar één collectie wijzen).
- Versies worden als tekst vergeleken (geen semver).
- Releases (2.0.0 bevroren vs. 2.1.0) via Git-tags en een versiewisselaar zijn nog niet uitgewerkt.
- Alleen PvE Netwerkbeveiliging is volledig geïmporteerd; de andere hoofdstukken zijn een selectie.

Licentie inhoud: CC BY-SA 4.0 (zoals het register). Cytoscape.js (MIT) staat in `static/js/vendor/`.
