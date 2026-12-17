---
title: "Z1.5.4 | BgZ: Identificatie en authenticatie-eisen"
slug_ta: "z1-5-4-bgz-identificatie-en-authenticatie-eisen"
weight: 213
parent: "z1-5-bgz-eisen"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-5-bgz-eisen"]
prev: "z1-5-3-bgz-notified-pull-eisen"
next: "z1-5-5-bgz-autorisatie-eisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-5-4-bgz-identificatie-en-authenticatie-eisen.md"
stelselversie: "2.0.0"
eisen_aantal: 5
---
Toelichting over de opgenomen attributen is te vinden onder [1.3 \| Schrijfwijze van objecten](/afsprakenstelsel/1-3-schrijfwijze-van-objecten/).

## Specifieke aanvullende eisen: Identificatie en authenticatie

Dit zijn specifieke aanvullende eisen die gelden bij de toepassing BgZ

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

Dit zijn de algemene generieke eisen die gelden bij de toepassing BgZ

{{< eis "TW-F-IA-001" >}}

{{< eis "TW-F-IA-002" >}}

{{< eis "TW-F-IA-003" >}}

{{< eis "TW-F-IA-004" >}}

{{< eis "TW-F-IA-005" >}}
