---
title: "Z3.5.4 | Cor: Identificatie en authenticatie-eisen"
slug_ta: "z3-5-4-cor-identificatie-en-authenticatie-eisen"
weight: 241
parent: "z3-5-cor-eisen"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z3-cor-implementatiewijzer-correspondentie", "z3-5-cor-eisen"]
prev: "z3-5-3-cor-notified-pull-eisen"
next: "z3-5-5-cor-autorisatie-eisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z3-5-4-cor-identificatie-en-authenticatie-eisen.md"
stelselversie: "2.0.0"
eisen_aantal: 5
---
Toelichting over de opgenomen attributen is te vinden onder [1.3 \| Schrijfwijze van objecten](/afsprakenstelsel/1-3-schrijfwijze-van-objecten/).

## Specifieke aanvullende eisen: Identificatie en authenticatie

Dit zijn specifieke aanvullende eisen die gelden bij de toepassing Correspondentie.

| **TW-T-BgZ-003** | **Workflow-task aanmaken** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET een Workflow-task aanmaken die voldoet aan de BgZ FHIR Workflow Task implementation. |
| **Vereiste** | MOET |
| **Functie** | Authenticatie Autorisatie |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Z1.4.2 \| BgZ: FHIR Workflow Task implementation](/afsprakenstelsel/z1-4-2-bgz-fhir-workflow-task-implementation/) |
| **Toetsingscategorie** | Geen |
| **Toetsingsvorm** | Technisch |
| **Niveau** | Specifiek |

| **TW-T-BgZ-004** | **Workflow-task interpreteren** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger MOET een Workflow-Task die voldoet aan het BgZ Workflow Task Profile kunnen interpreteren. |
| **Vereiste** | MOET |
| **Functie** | Authenticatie Autorisatie |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Z1.4.2 \| BgZ: FHIR Workflow Task implementation](/afsprakenstelsel/z1-4-2-bgz-fhir-workflow-task-implementation/) |
| **Toetsingscategorie** | Geen |
| **Niveau** | Specifiek |

## Generieke functie: Identificatie en authenticatie

Dit zijn de algemene generieke eisen die gelden bij de toepassing Correspondentie.

{{< eis "TW-F-IA-001" >}}

{{< eis "TW-F-IA-002" >}}

{{< eis "TW-F-IA-003" >}}

{{< eis "TW-F-IA-004" >}}

{{< eis "TW-F-IA-005" >}}
