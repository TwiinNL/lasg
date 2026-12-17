---
title: "10.2.6 | Generieke functie - Routering (Trial)"
slug_ta: "10-2-6-generieke-functie-routering"
weight: 111
parent: "10-2-kern-volume-0b-generieke-functies"
ancestors: ["10-technische-kern", "10-2-kern-volume-0b-generieke-functies"]
prev: "10-2-5-generieke-functie-adressering"
next: "10-2-7-generieke-functie-lokalisatie"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-2-6-generieke-functie-routering.md"
stelselversie: "2.0.0"
---
> [!WARNING]
>
> **Trial**

De generieke functie Routering staat als 'trail' implementatie in het Twiin Afsprakenstelsel. Dit betekent dat dit nog *niet normatief* is maar GTKs hier wel implementaties mee kunnen beproeven.

De belangrijkste reden voor de status trial voor de generieke functie Routering is dat deze een aanvulling is op de [Generieke Functie Adressering](https://www.generiekefuncties.nl/adressering). Adressering wordt momenteel door het Programma Landelijk Dekkend Netwerk ontwikkeld. In de architectuur van Adressering is gekozen voor het Landelijk Register Zorgaanbieders (LRZa) als de gemeenschappelijke voorziening waarop alle partijen aan moeten sluiten. Momenteel is deze voorziening nog niet beschikbaar waardoor er nu het Twiin Afsprakenstelsel voor Routering gekozen is dat de communicerende partijen bij elkaar de routeringsinformatie moeten raadplegen. Een andere architectuur, die op termijn vervangen zal gaan worden door de architectuur rondom het LRZa. De verwachting is dat de Generieke Functie Adressering met het LRZa als gemeenschappelijke voorziening medio 2027 beschikbaar komt.

Onder routering verstaan we de interne adressering van een binnenkomend bericht in een zorgaanbieder. Je zou het kunnen vergelijken met het 'ter-attentie-van-veld' dat in de fysieke post gebruikt wordt: het postadres is het technische end-point waar adressering over gaat (het brievenbusadres), het ter-attentie-van-veld gebruikt de ontvangende organisatie om een binnengekomen brief bij de juiste afdeling te krijgen.

De generieke functie routering vormt daarmee een aanvulling op de generieke functie adressering. Vooral grotere zorgorganisaties hebben behoefte aan het intern routeren van binnenkomende berichten naar de juiste locatie, afdeling of activiteit. Daarvoor moeten verzendende partijen de routeringsgegevens op de juiste manier toepassen. Ontvangende organisaties publiceren daarom de benodigde routeringsinformatie, zodat verzendende partijen kunnen raadplegen of en hoe routering voor bepaalde berichten wordt toegepast.

Het GTK van een deelnemer moet in staat zijn om deze gepubliceerde routeringsinformatie op te halen. Technisch gaat het hier om een klein deel van de digitale adresinformatie die dan opgehaald dient te worden en vervolgens gebruikt wordt in het verwijzen.
