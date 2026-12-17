---
title: "Release 1.2.1"
slug_ta: "release-1-2-1"
weight: 47
parent: "2-release-informatie"
ancestors: ["2-release-informatie"]
prev: "release-1-3-0"
next: "voorgaande-releases"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/release-1-2-1.md"
stelselversie: "2.0.0"
---
Onderstaande tabel toont de belangrijkste wijzigingen die zijn doorgevoerd in deze gepubliceerde release van het Twiin Afsprakenstelsel ten opzichte van de vorige versie. Per wijziging is er ook een verwijzing naar de desbetreffende pagina. Beperkte redactionele wijzigingen zoals herstel van typfouten en evidente verschrijvingen worden niet apart benoemd.

| **Release - Nr** | **Betreft** | **Verwijzing** |
|---|---|---|
| | 2024-06-02 Patch Release 1.2.1. In deze patch release zijn enkele teksten en begrippen aangescherpt en verbeterd. | |
| 1.2.1 - 25 | Aanscherping verhouding Twiin tot gemeenschappelijke voorzieningen met de toevoeging dat de Twiin Organisatie zich inspant om op landelijk niveau te participeren in de discussies zoals in het DTO, het IB en bij de normerkingstrajecten van de NEN en deze te ondersteunen door kennis in te brengen. De pagina Architectuur is geredigeerd; specifiek de paragraaf over Generieke Functies en Gemeenschappelijke voorzieningen. Daar stond ook een verwijzing naar landelijke ontwikkelingen wat een onnodige dubbeling was. | [4 \| Architectuur](/afsprakenstelsel/4-architectuur/) · [3.1 \| OUD Twiin in relatie tot EHDS, Wegiz, NVS, LVS en LDN](https://vzvz.atlassian.net/wiki/display/Twiin/3.1+%7C+OUD+Twiin+in+relatie+tot+EHDS%2C+Wegiz%2C+NVS%2C+LVS+en+LDN) |
| 1.2.1 - 24 | Fouten in de autorisatietabel hersteld betreffende rolcodes i.r.t. autorisatierichtlijn. De volgende rollen waren abusievelijk overgenomen uit de autorisatierichtlijn BgZ: * Gezondheidszorgpsycholoog (25.000) * Klinisch psycholoog (25.061) * Klinisch neuropsycholoog (25.063) * Verpleegkundige (30.000) Deze rollen zijn allen **niet**geautoriseerd om de BgZ te versturen of op te vragen. | [Z1.4.4 \| BgZ: Autorisatie](/afsprakenstelsel/z1-4-4-bgz-autorisatie/) |
| 1.2.1 - 23 | Toepassen juiste terminologie (Resource Server → Responding GtK) | [10.5.3 \| Twiin-03 \| Get Workflow Task](/afsprakenstelsel/10-5-3-twiin-03-get-workflow-task/) |
| 1.2.1 - 22 | URA moet in de notificatie staan. \[Red. Dit was nog een oud issue en was al doorgevoerd in de 1.2.0 versie.\] | [10.3.1 \| TTA FHIR - Notified pull](/afsprakenstelsel/10-3-1-tta-fhir-notified-pull/) |
| 1.2.1 - 21 | Toetreden deelnemer toegelicht in de zin dat deelnemer aangeeft welke Twiin Dienstverlener is betrokken. | [8.1.1 \| Aansluiten Twiin Deelnemer](/afsprakenstelsel/8-1-1-aansluiten-twiin-deelnemer/) |
| 1.2.1 - 20 | Releasebeleid toegelicht (vaststellen omvat ook release roadmap voor onderwerpen die nog in ontwikkeling zijn) | [6.5 \| Releasebeleid](/afsprakenstelsel/6-5-releasebeleid/) , [6.6 \| Reglementen](/afsprakenstelsel/6-6-reglementen/) |
| 1.2.1 - 19 | Tekstuele aanpassing: Mitz kan gebruikt worden voor lokalisatie, maar dat is voor patiënttoestemming niet relevant. Deze tekst is verwijderd. | [5.5 \| Vertrouwen: Toestemming](/afsprakenstelsel/5-5-vertrouwen-patienttoestemming/) |
| 1.2.1 - 18 | Aanscherping: Zorgmedewerkers worden geïdentificeerd met een landelijk uniek nummer (die ook uniek blijft). | [5.1 \| Vertrouwen: Identificatie](/afsprakenstelsel/5-1-vertrouwen-identificatie/) · [9.1 \| Validatievoorwaarden Twiin Deelnemer](/afsprakenstelsel/9-1-validatievoorwaarden-twiin-deelnemer/) |
| 1.2.1 - 17 | NaastURA ook de optionele mogelijkheid om andere identificatienummers te gebruiken. Ook toegevoegd dat men de codestelsels waaruit de identificatiecodes komen moeten worden toegevoegd. | [5.1 \| Vertrouwen: Identificatie](/afsprakenstelsel/5-1-vertrouwen-identificatie/) , [IHE ITI-40 \| Provide X-User Assertion](/afsprakenstelsel/ihe-iti-40-provide-x-user-assertion/) , [10.4.2 \| TTA FHIR - Authorization](/afsprakenstelsel/10-4-2-tta-fhir-authorization/) |
| 1.2.1 - 16 | Principe P4 aangepast met één extra zin bij de rationale van dit principe om duidelijk te maken dat ook bij validatie gezorgd wordt dat de belasting zo beperkt mogelijk is. | [4.2 \| Twiin Principes](/afsprakenstelsel/4-2-twiin-principes/) |
| 1.2.0 - 15 | Implementatiewijzer Verpleegkundige overdracht bevat een informatieve toelichting. | [OUD: Zx \| VO: implementatiewijzer Verpleegkundige overdracht - 1.2.0 Informative](https://vzvz.atlassian.net/wiki/spaces/Twiin/pages/126421184/OUD+Zx+VO+implementatiewijzer+Verpleegkundige+overdracht+-+1.2.0+Informative) |
| 1.2.0 - 14 | Implementatiewijzer Zorgtoepassing Geboortezorg bevat een informatieve toelichting. | [Z5 \| IGD: implementatiewijzer Geboortezorg 1.2.0 Informative](https://vzvz.atlassian.net/wiki/spaces/Twiin/pages/127762873/Z5+IGD+implementatiewijzer+Geboortezorg+1.2.0+Informative) |
| 1.2.0 - 13 | Implementatiewijzer Zorgtoepassing Beeldbeschikbaarheid herschreven in 3 volumes voor beproeving (status trial) inclusief PvE. | [Z2 \| BB: Implementatiewijzer Beeldbeschikbaarheid](/afsprakenstelsel/z2-bb-implementatiewijzer-beeldbeschikbaarheid/) |
| 1.2.0 - 12 | Implementatiewijzer Zorgtoepassing Correspondentie toegevoegd in 3 volumes voor beproeving (status trial) inclusief PvE. | [Z3 \| Cor: Implementatiewijzer Correspondentie](/afsprakenstelsel/z3-cor-implementatiewijzer-correspondentie/) |
| 1.2.0 - 11 | Implementatiewijzer Zorgtoepassing BgZ herschreven in 3 volumes voor beproeving (status trial) inclusief PvE. | [Z1 \| BgZ: Implementatiewijzer Basisgegevensset Zorg](/afsprakenstelsel/z1-bgz-implementatiewijzer-basisgegevensset-zorg/) |
| 1.2.0 - 10 | TA Notified Pull (Technical Agreement) Notified Pull opgenomen in het Twiin Afsprakenstelsel en zorgtoepassing BgZ. | [10.3.1 \| TTA FHIR - Notified pull](/afsprakenstelsel/10-3-1-tta-fhir-notified-pull/) · [Z1.2.1 \| TTA Exchanging BgZ - FHIR Notified Pull](/afsprakenstelsel/z1-2-1-tta-exchanging-bgz-fhir-notified-pull/) |
| 1.2.0 - 9 | Zorgtoepassingen onderdeel afsprakenstelsel naast de " generieke kern" met eigen versienr. | [Twiin Implementatiewijzer Zorgtoepassingen](/afsprakenstelsel/twiin-implementatiewijzer-zorgtoepassingen/) |
| 1.2.0 - 8 | Aansluit en implementatiewijzer herschreven in Technische Kern en onderverdeeld in 3 Volumes: * Volume 1 Uitwisselpatronen * Volume 2: Technical Agreements en Transacties (dit onderdeel is vanwege de doelgroep in het engels) * Volume 3: Content en metadata | [10 \| Technische kern](/afsprakenstelsel/10-technische-kern/) |
| 1.2.0 - 7 | Diensten zijn geactualiseerd en herschreven. Processen zijn ondergebracht bij de bijbehorende diensten waardoor het onderdeel processen is vervallen. | [8 \| Diensten](/afsprakenstelsel/8-diensten/) |
| 1.2.0 - 6 | Onderdeel Architectuur * Uitwerking uitwisselconcepten is verhuisd naar de Technische kern en heten nu uitwisselpatronen * Twiin als verbindend afsprakenstelsel toegelicht * Databeschikbaarheid uitgelegd | [4 \| Architectuur](/afsprakenstelsel/4-architectuur/) |
| 1.2.0 - 5 | Onderdeel Grondslag hernoemd naar Visie en volledig herschreven | [3 \| Missie, visie en doelstellingen](/afsprakenstelsel/3-missie-visie-doelstellingen/) |
| 1.2.0 - 3 | Begrip GtK verduidelijkt | [Begrip: GTK](/afsprakenstelsel/begrip-gtk/) |
| 1.2.0 - 2 | Voorwaarden (voorheen onderdeel van de aansluit- en implementatiewijzer) op het hoogste niveau gebracht en verbeterd, verduidelijkt, beknopter en concreter gemaakt nav ervaringen met release 1.1 bèta. Begrip en voorwaarden GtK-netwerk is vervallen en is opgenomen als eis aan het GtK. | [9 \| Voorwaarden](/afsprakenstelsel/9-voorwaarden/) |
| 1.2.0 - 1 | Releasebeleid toegevoegd | [6.5 \| Releasebeleid](/afsprakenstelsel/6-5-releasebeleid/) |
