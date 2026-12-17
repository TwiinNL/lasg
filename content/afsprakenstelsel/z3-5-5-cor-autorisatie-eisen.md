---
title: "Z3.5.5 | Cor: Autorisatie-eisen"
slug_ta: "z3-5-5-cor-autorisatie-eisen"
weight: 242
parent: "z3-5-cor-eisen"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z3-cor-implementatiewijzer-correspondentie", "z3-5-cor-eisen"]
prev: "z3-5-4-cor-identificatie-en-authenticatie-eisen"
next: "z3-5-6-cor-toestemmingseisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z3-5-5-cor-autorisatie-eisen.md"
stelselversie: "2.0.0"
eisen_aantal: 4
---
Toelichting over de opgenomen attributen is te vinden onder [1.3 \| Schrijfwijze van objecten](/afsprakenstelsel/1-3-schrijfwijze-van-objecten/).

## Specifieke aanvullende eisen: Autorisatie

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

| **TW-T-BgZ-011** | **Raadplegen binnen 1 jaar** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Het raadplegen van de gegevens MOET plaatsvinden binnen de geldigheidsduur van de verwijzing/overdracht: 1 jaar. Dit is het laatste moment in de tijd waarop nog op basis van de veronderstelde toestemming de informatie mag worden opgevraagd. De geldigheidsduur moet worden opgenomen in de Task. Daarna is de veronderstelde toestemming niet meer geldig bij de verwijzende/overdragende instelling en mag de informatie alleen op basis van de use case 'Opvraging BgZ bij eerdere behandelaar' en vooraf vastgelegde uitdrukkelijke patiënttoestemming worden opgevraagd via een elektronisch uitwisselingssysteem. |
| **Toelichting** | De geldigheidsduur van een verwijzing dan wel overdracht binnen de tweede lijn is gebaseerd op de geldigheidsduur die gehanteerd wordt tussen de eerste en tweedelijns verwijzingen, namelijk één jaar. Dit afgestemd met de volgende koepels FMS, NVZ, NFU en ZKN en wordt tot nader order gehanteerd als veldnorm. |
| **Vereiste** | MOET |
| **Functie** | Autorisatie |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Toetsingscategorie** | Via (kwaliteits)richtlijn |
| **Niveau** | Specifiek |

## Generieke functie: Autorisatie

Dit zijn de algemene generieke eisen die gelden bij de toepassing Correspondentie.

{{< eis "TW-F-AU-001" >}}

{{< eis "TW-F-AU-002" >}}

{{< eis "TW-F-AU-003" >}}

{{< eis "TW-F-AU-004" >}}
