---
title: "Z1.5.1 | BgZ: Validatie-eisen"
slug_ta: "z1-5-1-bgz-validatie-eisen"
weight: 210
parent: "z1-5-bgz-eisen"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-5-bgz-eisen"]
prev: "z1-5-bgz-eisen"
next: "z1-5-2-bgz-ketentest-eisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-5-1-bgz-validatie-eisen.md"
stelselversie: "2.0.0"
---
De eisen hieronder zijn validatie-eisen geldend voor de BgZ. Toelichting over de opgenomen attributen is te vinden onder [1.3 \| Schrijfwijze van objecten](/afsprakenstelsel/1-3-schrijfwijze-van-objecten/).

## BgZ: Validatie-eisen

| **TW-T-BgZ-001** | **Toepassing autorisatierichtlijn BgZ** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET borgen dat de autorisatierichtlijn BgZ is toegepast. |
| **Toelichting** | Concreet betekent dit dat alleen de in de richtlijn geautoriseerde rollen een andere partij mogen notificeren voor het ophalen van de BgZ en de daarbij behorende correspondentie. De autorisatie op het versturen/ophalen van de BgZ en correspondentie sluit aan op de autorisatie voor een verwijzing, dit betekent dat, dat dit in onder mandaat kan worden uitgevoerd, zoals in de autorisatierichtlijn BgZ is beschreven. De mandaterende rol moet dan wél zelf geautoriseerd zijn om de BgZ en correspondentie te mogen versturen of opvragen. De GTK Verzender mag vervolgens vertrouwen op de interne autorisatieregels bij de GTK Ontvanger (indien deze een valide authorization base heeft, zie ook TW-P-NP-009) |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Z1.4.4 \| BgZ: Autorisatie](/afsprakenstelsel/z1-4-4-bgz-autorisatie/) [PvE \| Notified Pull](/afsprakenstelsel/pve-notified-pull/) |
| **Toetsingscategorie** | Geen |
| **Toetsingsvorm** | Zelfverklaring |
| **Niveau** | Specifiek |

| **TW-T-BgZ-002** | **Access policy en autorisatiematrix** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender heeft het afgesproken access policy geïmplementeerd bij het verzenden van een notificatie. GTK Verzender MAG door gebruikers met de in de autorisatiematrix opgesomde rollen een BgZ en de bijbehorende correspondentie laten verzenden |
| **Vereiste** | MAG |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Z1.4.4 \| BgZ: Autorisatie](/afsprakenstelsel/z1-4-4-bgz-autorisatie/) |
| **Toetsingscategorie** | Via programma |
| **Toetsingsvorm** | Zelfverklaring |
| **Niveau** | Specifiek |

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

| **TW-T-BgZ-005** | **Notificatie-task aanmaken** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET een Notificatie-task aanmaken die voldoet aan het afgesproken profiel. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) [Z1.4.1 \| BgZ: FHIR Task reference codes](/afsprakenstelsel/z1-4-1-bgz-fhir-task-reference-codes/) [Z3.3.1 \| Twiin-01 \| Send Cor Notification Task](/afsprakenstelsel/z3-3-1-twiin-01-send-cor-notification-task/) |
| **Toetsingscategorie** | Geen |
| **Toetsingsvorm** | Technisch |
| **Niveau** | Specifiek |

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

| **TW-T-BgZ-007** | **FHIR-resources volgens BgZ beschikbaarstellen** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET FHIR-resources conform de implementation guide van de informatiestandaard BgZ beschikbaar kunnen stellen. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ |
| **Referenties** | <https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1_BgZ_2017_Technical_IG> |
| **Toetsingscategorie** | Via Twiin |
| **Toetsingsvorm** | Technisch |
| **Niveau** | Specifiek |

| **TW-T-BgZ-008** | **FHIR-resources volgens BgZ interpreteren** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger MOET FHIR-resources conform de implementation guide van de informatiestandaard BgZ kunnen interpreteren. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | <https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1_BgZ_2017_Technical_IG> |
| **Toetsingscategorie** | Geen |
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

| **TW-T-BgZ-010** | **Correspondentie interpreteren** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger MOET correspondentie/ niet-discrete data conform Z3 \| COR: Implementatiewijzer Correspondentie kunnen interpreteren. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Z3 \| Cor: Implementatiewijzer Correspondentie](/afsprakenstelsel/z3-cor-implementatiewijzer-correspondentie/) |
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
