---
title: "Z3.5.1 | Cor: Validatie-eisen"
slug_ta: "z3-5-1-cor-validatie-eisen"
weight: 238
parent: "z3-5-cor-eisen"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z3-cor-implementatiewijzer-correspondentie", "z3-5-cor-eisen"]
prev: "z3-5-cor-eisen"
next: "z3-5-2-cor-ketentest-eisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z3-5-1-cor-validatie-eisen.md"
stelselversie: "2.0.0"
---
De eisen hieronder zijn validatie-eisen geldend voor Correspondentie. Toelichting over de opgenomen attributen is te vinden onder [1.3 \| Schrijfwijze van objecten](/afsprakenstelsel/1-3-schrijfwijze-van-objecten/).

## Correspondentie: Validatie-eisen

| **TW-T-BgZ-006** | **Notificatie-task interpreteren** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger MOET een Notificatie-task die voldoet aan het afgesproken profiel kunnen interpreteren. |
| **Toelichting** | Voor typering van Task.input met SNOMED CT- of LOINC-codes geldt de lijst in Z1.4.1.

> [!INFO]
> Deze lijst vervalt bij opname van de TTA FHIR - Harmonized Notified Pull (v2.x); typering op FHIR-profiel heeft de voorkeur (zie Z1.3.1).                                                                                                     |

| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) [Z1.4.1 \| BgZ: FHIR Task reference codes](/afsprakenstelsel/z1-4-1-bgz-fhir-task-reference-codes/) [Z3.3.1 \| Twiin-01 \| Send Cor Notification Task](/afsprakenstelsel/z3-3-1-twiin-01-send-cor-notification-task/) |
| **Toetsingscategorie** | Via Twiin |
| **Toetsingsvorm** | Technisch |
| **Niveau** | Specifiek |

| **TW-T-BgZ-009** | **Correspondentie beschikbaarstellen** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET correspondentie/ niet-discrete data conform Z3 \| COR: Implementatiewijzer Correspondentie beschikbaar kunnen stellen. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Z3 \| Cor: Implementatiewijzer Correspondentie](/afsprakenstelsel/z3-cor-implementatiewijzer-correspondentie/) |
| **Toetsingscategorie** | Via Twiin |
| **Toetsingsvorm** | Technisch |
| **Niveau** | Specifiek |

| **TW-T-BgZ-012** | **Send Notification parameters** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Een GTK Verzender MOET, indien de beoogde GTK Ontvanger dit vereist, de definitionReference in de Send Notification vullen met de daardoor aangeleverde parameters |
| **Toelichting** | Deze parameters bieden de GTK Ontvanger de mogelijkheid om een binnenkomende notificatie intern verder te routeren. Het is aan de Twiin Deelnemer om deze lijsten te verspreiden onder de Twiin Deelnemers. |
| **Vereiste** | MOET |
| **Functie** | Routering |
| **Rol** | GTK Twiin Deelnemer |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [10.4.5 \| TTA - Addressing](/afsprakenstelsel/10-4-5-tta-addressing/) |
| **Toetsingscategorie** | Via Twiin |
| **Toetsingsvorm** | Technisch |
| **Niveau** | Specifiek |

| **TW-T-BgZ-013** | **Beschikbaarheid GTK en systemen achter GTK** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Het GTK en systemen 'achter het GTK' MOETEN ieder een beschikbaarheid van minimaal 99,5% hebben. |
| **Toelichting** | Dit percentage is gebaseerd op de vuistregel dat dit: * Betrouwbaar genoeg is voor deze toepassing. * De kosten beperkt houdt in vergelijking met hogere beschikbaarheidsniveaus (\>99,9%), waarin deze exponentieel stijgen. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Toetsingscategorie** | Via Twiin |
| **Toetsingsvorm** | Zelfverklaring |
| **Niveau** | Specifiek |
