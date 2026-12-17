---
title: "Release 1.5.0"
slug_ta: "release-1-5-0"
weight: 42
parent: "2-release-informatie"
ancestors: ["2-release-informatie"]
prev: "release-2-0-0"
next: "release-1-4-1"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/release-1-5-0.md"
stelselversie: "2.0.0"
---
> [!INFO]
>
> **Release:** Twiin \| Releases \| AS \| 2026.Q2: Minorslot
>
> **Versie:** 1.5.0
>
> **Publicatiedatum:** 2026-05-28
>
> **Omschrijving:** Dit is de vastgestelde release 1.5.0 voor publicatie.

Onderstaande tabel toont de belangrijkste wijzigingen die zijn doorgevoerd in deze gepubliceerde release van het Twiin Afsprakenstelsel ten opzichte van de vorige versie. Per wijziging is er ook een verwijzing naar de desbetreffende pagina. De impact is weergegeven met een `x` in de toepasselijke kolom. Beperkte redactionele wijzigingen zoals herstel van typfouten en evidente verschrijvingen worden niet apart benoemd.

| **Release - Nr** | **Betreft** | **Verwijzing** | **Impact** | | |
|---|---|---|---|---|---|
| | Minor release 1.5.0 | | Deelnemer | Dienstverlener | GTK |
| 1.5.0 - 15 | De canonical URLs `http://fhir.twiin.nl/fhir/CodeSystem/TaskCode` en `http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile` zijn doorgevoerd. | [10.6.2.1 \| Twiin-07 \| Token Request](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/) · [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) · [10.5.2 \| Twiin-02 \| Cancel Notification Task](/afsprakenstelsel/10-5-2-twiin-02-cancel-notification-task/) · [Z1.4.2 \| BgZ: FHIR Workflow Task implementation](/afsprakenstelsel/z1-4-2-bgz-fhir-workflow-task-implementation/) · [Z1.4.3 \| BgZ: FHIR examples](/afsprakenstelsel/z1-4-3-bgz-fhir-examples/) | | | x |
| 1.5.0 - 14 | Eisen voor het communicatiepatroon Notified Pull zijn herschreven naar RFC2119 en verduidelijkt en daarnaast hebben zij nieuwe codering gekregen | [PvE \| Notified Pull](/afsprakenstelsel/pve-notified-pull/) | | | x |
| 1.5.0 - 13 | De TTA Adressering is aangevuld met nieuwe routeringsafspraken. Dit heeft geresulteerd in de volgende wijzigingen: * het IHE mCSD-profile is opgenomen * Get ActivityDefinition / PlanDefinition is toegevoegd * de tijdelijke afspraken bij 10.5.3 en 10.5.1 zijn definitieve afspraken geworden. * toegevoegd dat partijen hun routing informatie (via de HCS) delen | [10.4.5 \| TTA - Addressing](/afsprakenstelsel/10-4-5-tta-addressing/) · [10.5.10 \| IHE ITI-90 \| Get Healthcare Service](/afsprakenstelsel/10-5-10-ihe-iti-90-get-healthcare-service/) · [10.5.11 \| Twiin-08 \| Get ActivityDefinition / PlanDefinition](/afsprakenstelsel/10-5-11-twiin-08-get-activitydefinition-plandefinition/) · [10.5.3 \| Twiin-03 \| Get Workflow Task](/afsprakenstelsel/10-5-3-twiin-03-get-workflow-task/) · [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) | x | | x |
| 1.5.0 - 12 | De risicoanalyse is geactualiseerd op basis van input van de privacy- en securityraad. | [8.4 \| Risicoanalyse](/afsprakenstelsel/8-4-risicoanalyse/) | x | x | x |
| 1.5.0 - 11 | In hoofdstuk 8.2.1. is de tabel met validatiestappen geactualiseerd | [8.2.1 \| Validatie Twiin Deelnemer](/afsprakenstelsel/8-2-1-validatie-twiin-deelnemer/) | x | - | |
| 1.5.0 -10 | In hoofdstuk 8.3.1 is toegevoegd dat bij een melding een verwachte oplostermijn wordt genoteerd. | [8.3.1 \| Incidentmelding](/afsprakenstelsel/8-3-1-incidentmelding/) | x | | - |
| 1.5.0 - 9 | In hoofdstuk 8.3 is toegevoegd dat de GTK Leverancier ook meldingen kan loggen in het Twiin Serviceportaal. | [8.3 \| Ketenregie](/afsprakenstelsel/8-3-ketenregie/) | | | x |
| 1.5.0 - 8 | Eisen voor de functie Adressering zijn herschreven naar RFC2119 en verduidelijkt en daarnaast hebben zij nieuwe codering gekregen | [PvE \| Adressering](/afsprakenstelsel/pve-adressering/) | | | x |
| 1.5.0 - 7 | Eisen voor de functie Logging zijn herschreven naar RFC2119 en verduidelijkt en daarnaast hebben zij nieuwe codering gekregen | [PvE \| Logging](/afsprakenstelsel/pve-logging/) | | | x |
| 1.5.0 - 6 | Eisen voor de functie Toestemming zijn herschreven naar RFC2119 en verduidelijkt en daarnaast hebben zij nieuwe codering gekregen | [PvE \| Toestemming](/afsprakenstelsel/pve-toestemming/) | | | x |
| 1.5.0 - 5 | Eisen voor de functie Autorisatie zijn herschreven naar RFC2119 en verduidelijkt en daarnaast hebben zij nieuwe codering gekregen | [PvE \| Autorisatie](/afsprakenstelsel/pve-autorisatie/) | | | x |
| 1.5.0 - 4 | Eisen voor de functie Identificatie en Authenticatie zijn herschreven naar RFC2119 en verduidelijkt en daarnaast hebben zij nieuwe codering gekregen, daarnaast: * is TW-F-IA-003 (BgZ-2a-AA-01 / BgZ-2a-AA-02) in lijn met omschrijving als verplichting/vereiste aangepast naar 'ZOU MOETEN' | [PvE \| Identificatie en authenticatie](/afsprakenstelsel/pve-identificatie-en-authenticatie/) | x | | x |
| 1.5.0 - 3 | Validatie-eisen en aanvullende eisen voor zorgtoepassing BgZ zijn herschreven naar RFC2119 en verduidelijkt, daarnaast: * hebben de eisen nieuwe codering gekregen * zijn de aanvulllende eisen BgZ-1-FO-22 en BgZ-1-FO-24 samengevoegd | [Z1.5.1 \| BgZ: Validatie-eisen](/afsprakenstelsel/z1-5-1-bgz-validatie-eisen/) · [Z1.5.2 \| BgZ: Ketentest-eisen](/afsprakenstelsel/z1-5-2-bgz-ketentest-eisen/) | | | x |
| 1.5.0 - 2 | Algemene aanpassingen rondom eisen: * hoofdstuk 'Twiin Implementatiewijzer Generiek' is toegevoegd. In dit hoofdstuk staan verschillende eisen (opnieuw) gebundeld voor verschillende rollen. Dit maakt het gemakkelijker om te bekijken welke eisen voor wie gelden. * alle eisen hebben nieuwe attributen gekregen om te verhelderen hoe en waar deze van toepassing zijn. Het id uit de vorige publicatie is opgenomen in het veld *legacy code.* | [Twiin Implementatiewijzer Generiek](/afsprakenstelsel/twiin-implementatiewijzer-generiek/) | x | - | x |
| 1.5.0 - 1 | De afspraken die zijn gemaakt over de invulling van een 'Veilig Netwerk' zijn toegevoegd, daarnaast: * zijn bestaande netwerkbeveiligingseisen herschreven naar RFC2119 en verduidelijkt * zijn de eisen voorzien van een nieuwe codering * is eis TW-F-NB-044 (5.030 / BgZ-2a-NS-03) aangepast omdat ChaCha20-Poly1305 niet voldoet aan de Amerikaanse eisen van het NIST en daarmee niet altijd ondersteund wordt door leveranciers. | [PvE \| Netwerkbeveiliging Twiin Deelnemer](/afsprakenstelsel/pve-netwerkbeveiliging-twiin-deelnemer/) · [PvE \| Netwerkbeveiliging GTK](/afsprakenstelsel/eisen-netwerkbeveiliging/) · [PvE \| Ketenregie](/afsprakenstelsel/pve-ketenregie/) | x | - | x |
