---
title: "Z1.2.1.3 | BgZ: Routing (Trial)"
slug_ta: "z1-2-1-3-bgz-routing"
weight: 193
parent: "z1-2-1-tta-exchanging-bgz-fhir-notified-pull"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-2-bgz-volume-1-twiin-technical-agreement", "z1-2-1-tta-exchanging-bgz-fhir-notified-pull"]
prev: "z1-2-1-2-bgz-authentication-authorization"
next: "z1-2-2-tta-retrieving-bgz-fhir-direct-pull"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-2-1-3-bgz-routing.md"
stelselversie: "2.0.0"
---
> [!WARNING]
>
> **Trial**

De generieke functie Routering staat als 'trail' implementatie in het Twiin Afsprakenstelsel. Dit betekent dat dit nog *niet normatief* is maar GTKs hier wel implementaties mee kunnen beproeven.

De belangrijkste reden voor de status trial voor de generieke functie Routering is dat deze een aanvulling is op de [Generieke Functie Adressering](https://www.generiekefuncties.nl/adressering). Adressering wordt momenteel door het Programma Landelijk Dekkend Netwerk ontwikkeld. In de architectuur van Adressering is gekozen voor het Landelijk Register Zorgaanbieders (LRZa) als de gemeenschappelijke voorziening waarop alle partijen aan moeten sluiten. Momenteel is deze voorziening nog niet beschikbaar waardoor er nu het Twiin Afsprakenstelsel voor Routering gekozen is dat de communicerende partijen bij elkaar de routeringsinformatie moeten raadplegen. Een andere architectuur, die op termijn vervangen zal gaan worden door de architectuur rondom het LRZa. De verwachting is dat de Generieke Functie Adressering met het LRZa als gemeenschappelijke voorziening medio 2027 beschikbaar komt.

Nu de TA-Routering is vastgesteld is de ambitie om de verplichting tot het gebruik ervan bij de Twiin toepassing BgZ Notified Pull in het Twiin Afsprakenstelsel door te voeren. Dit onderdeel beschrijft de minimale implementatie om deze uitwisseling te ondersteunen. Er is gekozen voor een minimale implementatie om zodoende het gebruik van routering relatief snel op landelijke schaal toe te kunnen passen.

## Kaders en voorwaarden

* Voor deze implementatie MOETEN de zorgaanbieder en het GTK de ActivityDefinitions (AD) publiceren. De partijen MOETEN AD kunnen raaplegen om deze gegevens in de notification te kunnen meegeven.

* Twiin vult ZORG-AB met adresseringsgegevens van gevalideerde Twiin Deelnemers.

* ChipSoft beheert hun eigen routeringsadresboek waarin de AD's worden gepubliceerd.

* Beheerders bij zorgaanbieders bij EPD achter Zorgplatform onderhouden hun eigen AD-inrichting.

* GTK Beheer zetten de endpoints waar de (AD/HCS) gevonden kunnen worden in ZORG-AB.

* Voor minimale oplevering blijft deze implementatie beperkt tot AD:

  * Dit om verdere uitwerking (in Twiin-najaarsrelease of opvolgend) in lijn te kunnen houden met toekomstige implementaties van TA Routering, zoals harmonisatie met eOverdracht. Die implementatie werkt met locations en sub-locations, waarbij verzender aangeeft bij welke locatie de zorg nodig is. Bijvoorbeeld de opties Wijkteam-A en Wijkteam-B, waarbij de verzender de keuze maakt. Overkoepelend wil je na harmonisatie als verzender de keuze maken tussen verwijzen op locatie of organisatie.

  * Dit om de inrichting / combinatie van ZORG-AB en LRZa af te wachten icm mCSD
