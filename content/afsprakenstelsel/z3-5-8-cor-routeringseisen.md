---
title: "Z3.5.8 | Cor: Routeringseisen (Trial)"
slug_ta: "z3-5-8-cor-routeringseisen"
weight: 245
parent: "z3-5-cor-eisen"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z3-cor-implementatiewijzer-correspondentie", "z3-5-cor-eisen"]
prev: "z3-5-7-cor-adresseringseisen"
next: "z3-5-9-cor-loggingeisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z3-5-8-cor-routeringseisen.md"
stelselversie: "2.0.0"
eisen_aantal: 4
---
> [!WARNING]
>
> **Trial**

De generieke functie Routering staat als 'trail' implementatie in het Twiin Afsprakenstelsel. Dit betekent dat dit nog *niet normatief* is maar GTKs hier wel implementaties mee kunnen beproeven.

De belangrijkste reden voor de status trial voor de generieke functie Routering is dat deze een aanvulling is op de [Generieke Functie Adressering](https://www.generiekefuncties.nl/adressering). Adressering wordt momenteel door het Programma Landelijk Dekkend Netwerk ontwikkeld. In de architectuur van Adressering is gekozen voor het Landelijk Register Zorgaanbieders (LRZa) als de gemeenschappelijke voorziening waarop alle partijen aan moeten sluiten. Momenteel is deze voorziening nog niet beschikbaar waardoor er nu het Twiin Afsprakenstelsel voor Routering gekozen is dat de communicerende partijen bij elkaar de routeringsinformatie moeten raadplegen. Een andere architectuur, die op termijn vervangen zal gaan worden door de architectuur rondom het LRZa. De verwachting is dat de Generieke Functie Adressering met het LRZa als gemeenschappelijke voorziening medio 2027 beschikbaar komt.

Toelichting over de opgenomen attributen is te vinden onder [1.3 \| Schrijfwijze van objecten](/afsprakenstelsel/1-3-schrijfwijze-van-objecten/).

## Specifieke aanvullende eisen: Routering

Dit zijn specifieke aanvullende eisen die gelden bij de toepassing Correspondentie.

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

## Toepassing generieke functie: Routering

Dit zijn generieke eisen waar implicaties zijn bij de toepassing Correspondentie.

{{< eis "TW-F-RO-001" >}}

{{< eis "TW-F-RO-002" >}}

| **TW-F-RO-003b** | **Rol adresboeken bij routering: bulk-actualisatie** |
|---|---|
| **Status** | Trial |
| **Omschrijving** | Adresboeken ZOUDEN andere adresboeken 1x per 24u MOETEN raadplegen om gegevens te actualiseren. |
| **Toelichting** | In de toekomst is er de intentie om vaker dan 24u bevragen om gegevens actueel te houden. |
| **Vereiste** | ZOU MOETEN |
| **Implicatie bij toepassing** | ZORG-AB dient Zorgplatform 1x per 24u te bevragen op aanpassingen. Een adresboek, zoals Zorgplatform Adresboek dient ZORG-AB 1x per 24u te bevragen. |
| **Functie** | Routering |
| **Rol** | GTK |
| **Toepassing** | BgZ Correspondentie |
| **Niveau** | Generiek |

| **TW-F-RO-004b** | **Rol adresboeken bij routering: gerichte actualisatie (real-time)** |
|---|---|
| **Status** | Trial |
| **Omschrijving** | Adresboeken ZOUDEN bij een gerichte actualisatievraag vanuit een leverancier gegevens realtime MOETEN opvragen bij de andere adresboeken |
| **Toelichting** | Real-time betekent vooralsnog (tot aan implementatie van mCSD) het opvragen van de reeds geüpdatet wijzigingen die gecached (kunnen) zijn. |
| **Vereiste** | ZOU MOETEN |
| **Implicatie bij toepassing** | ZORG-AB vraagt aan Zorgplatform de laatste actuele routeringsinformatie. Zorgplatform vraagt aan ZORG-AB de laatste actuele routeringsinformatie |
| **Functie** | Routering |
| **Rol** | GTK |
| **Toepassing** | BgZ Correspondentie |
| **Niveau** | Generiek |

{{< eis "TW-F-RO-005" >}}

## Generieke functie: Routering

Dit zijn de algemene generieke eisen die gelden bij de toepassing Correspondentie.

{{< eis "TW-F-RO-007" >}}

| **TW-F-RO-003c** | **Rol EPD Ontvanger bij routering: routeren op postvak** |
|---|---|
| **Status** | Trial |
| **Omschrijving** | Het EPD Ontvanger MOET een inkomend bericht op basis van het meegestuurde postvak routeren naar de bijbehorende afdeling, locatie of activiteit. |
| **Vereiste** | MOET |
| **Functie** | Routering |
| **Rol** | GTK |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Niveau** | Generiek |

| **TW-F-RO-003a** | **Rol EPD Verzender bij routering: postvak bepalen en meesturen** |
|---|---|
| **Status** | Trial |
| **Omschrijving** | Het EPD Verzender MOET de postvakken van de ontvangende zorgaanbieder ophalen via ZORG-AB of via een GTK met adresboek, en MOET het gekozen postvak meesturen in het bericht zoals vastgelegd in de zorgtoepassing. |
| **Vereiste** | MOET |
| **Functie** | Routering |
| **Rol** | GTK |
| **Actor** | EPD Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Niveau** | Generiek |

| **TW-F-RO-004a** | **Rol leverancier bij routering: gerichte actualisatie (real-time)** |
|---|---|
| **Status** | Trial |
| **Omschrijving** | Een GTK MOET het mogelijk maken dat de deelnemer per verwijzing een uitvraag naar het eigen adresboek kunnen doen en de laatste routeringsinformatie kunnen ontvangen. |
| **Toelichting** | Het eigen adresboek moet volgens eis TW-F-RO-003b de adresboekdata actueel houden door andere adresboeken te raadplegen op wijzigingen. |
| **Vereiste** | MOET |
| **Functie** | Routering |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Niveau** | Generiek |
