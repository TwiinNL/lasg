---
title: "6.5 | Releasebeleid"
slug_ta: "6-5-releasebeleid"
weight: 69
parent: "6-governance"
ancestors: ["6-governance"]
prev: "6-4-verklaring-gtk-leverancier"
next: "6-6-reglementen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/6-5-releasebeleid.md"
stelselversie: "2.0.0"
---
Het Twiin Afsprakenstelsel ontwikkelt zich voortdurend. Ontwikkelingen binnen en rondom het Twiin Afsprakenstelsel kunnen aanleiding geven om afspraken uit het stelsel te wijzigen. De [Twiin Organisatie](/afsprakenstelsel/begrip-twiin-organisatie/) spant zich ervoor in om te borgen dat wijzigingen in wet- en regelgeving en normen zo goed mogelijk worden verwerkt in het Twiin Afsprakenstelsel door middel van het uitbrengen van nieuwe releases. Waar mogelijk levert de Twiin Organisatie inbreng bij de landelijke ontwikkelingen die impact hebben op het Twiin Afsprakenstelsel. Daarnaast wordt continu aandacht besteed aan de toegankelijkelijkheid en toepasbaarheid van het afsprakenstelsel om de belasting in het veld te minimaliseren.

## **Versionering, geldigheid en publicatie**

Twiin kent de volgende soorten releases:

* **Major:** Deze release bevat wijzigingen die invloed hebben op de functionaliteit, techniek of governance en mogelijk niet backwards compatible zijn.

* **Minor:** Wijzigingen die invloed hebben op de functionaliteit en backwards compatible zijn.

* **Patch**: Wijzigingen die geen invloed hebben op de functionaliteit en backwards compatible zijn.

* **Hot-fix:** Urgente wijzigingen die buiten de reguliere releasecadans om worden doorgevoerd om een kritieke fout of een beveiligingsrisico op te lossen.

> [!INFO]
> Wijzigingen kunnen, afhankelijk van de impact, leiden tot gerichte (her)validatie, bijvoorbeeld wanneer de wijziging een specifieke niet-compatibele aanpassing vereist.

De Twiin Organisatie hanteert de Semantic Versioning-specificatie voor het versiebeheer, zie [https://semver.org](https://semver.org/) . Dit betekent dat het versienummer wordt weergegeven door 3 nummers die met een punt zijn gescheiden (x.y.z waarbij x de majorrelease is, y de minor en z de patch).

**Releasefrequentie**

* De Twiin Organisatie publiceert maximaal tweemaal (2) per jaar een major of minor release.

* De Twiin Organisatie kan op ieder moment patch releases uitbrengen als dat nodig is, zoals voor het herstellen van fouten, maar heeft de intentie om dit frequent per kwartaal te releasen.

> [!INFO]
> Naast de geplande releases kunnen **hot-fixes** worden uitgebracht: wijzigingen die met spoed op korte termijn nodig zijn.

Twiin streeft de volgende releasecadans voor het afsprakenstelsel na. Dit betekent dat in genoemde periodes de aangevinkte soorten releases kunnen worden gepubliceerd.

| **Moment** | **Soort release** | | |
|---|---|---|---|
| | Major | Minor | Patch |
| Q1 | | | x |
| Q2: mei of juni | x | x | x |
| Q3 | | | x |
| Q4: december | x | x | x |

**Geldigheid**

Bij de uitrol van een **Minor** release zijn zowel de actuele als de voorlaatste release geldig (ook wel n-1 genoemd). Dit betekent dat Twiin Deelnemers, GTK's en GTK Beheerders maximaal één (1) jaar de tijd hebben om de nieuwe release te implementeren en dat beide releases gelijktijdig geldig zijn. Bij de uitrol van een **Major** release geldt geen n-1. De Twiin Organisatie stemt met de Overlegtafels een implementatietermijn en -moment af. Een hot-fix kan een eigen, korte implementatietermijn hebben.

## Besluitvorming, fasering en status

**Besluitvorming**

Het [Twiin Bestuur](/afsprakenstelsel/begrip-twiin-bestuur/) besluit over het vaststellen van een nieuwe release en over de 'Release roadmap' met de onderwerpen voor een eerstvolgende release. De Twiin Deelnemers, Twiin Dienstverleners, GTK Beheerders en GTK Leveranciers zijn vertegenwoordigd bij deze besluitvorming zoals vastgelegd in het [Reglement Overlegtafels](/afsprakenstelsel/6-6-1-reglement-overlegtafels/). Het Twiin Bestuur weegt hierbij expliciet de adviezen mee van de Overlegtafels en motiveert eventuele afwijkingen van deze adviezen.

**Autorisatieproces landelijke afspraken**

Als het gaat om afspraken, eisen of specificaties met het [label Landelijke afspraak](/afsprakenstelsel/begrip-label-landelijke-afspraak/) is een positief besluit over de toekenning van dat label in een nieuwe release enkel mogelijk na akkoord van de [Autorisator](/afsprakenstelsel/begrip-autorisator/). Ook wijziging van afspraken, eisen of specificaties met het label Landelijke afspraak in een nieuwe release is enkel mogelijk met een positief besluit van de Autorisator. De Autorisator besluit enkel na ontvangst van advies van zowel de Eindgebruikersraad op basis van het [Reglement EGR](/afsprakenstelsel/6-6-2-reglement-eindgebruikersraad/) als van de Stelselafstemmingsraad op basis van het [Reglement SAR](/afsprakenstelsel/6-6-3-reglement-stelselafstemmingsraad/). De Autorisator weegt bij de besluitvorming expliciet de adviezen mee van de Eindgebruikersraad en de Stelselafstemmingsraad en motiveert eventuele afwijkingen van deze adviezen. Bij ontbreken van een positief besluit over de toekenning of het behoud van het label Landelijke afspraak, kan het Twiin Bestuur besluiten om de afspraak, eis of specificatie alsnog op te nemen in het Twiin Afsprakenstelsel maar dan zonder het label.

**Fasering en status**

Een release en daartoe behorende onderdelen van het Twiin Afsprakenstelsel kent twee statussen:

* Een versie met de status **Normatief**: dit zijn de actuele en voorlaatste releases.

* Een versie met de status **Uitgefaseerd**: dit is een versie die niet normatief is.

Nieuwe of gewijzigde onderwerpen kunnen via twee vormen gepubliceerd worden, elk met een eigen vorm van beproeving:

* Ontwikkeling en review met publicatie in het [Twiin Ontwikkelsupplement](https://ontwikkelsupplement.twiin.nl/). Deze vorm staat los van de governance en het releasebeheer van het Twiin Afsprakenstelsel en is niet-normatief.

* Opname in het **afsprakenstelsel** na consultatie en vaststelling door het Twiin Bestuur.

Aan onderdelen in het stelsel, zoals een (zorg)toepassing in een implementatiewijzer kan aanvullend de status **Trial** worden toegekend. Dit is een versie voor beproeving in een pilot, waarmee wordt bedoeld een beproeving in een productieomgeving met echte cliëntgegevens.
