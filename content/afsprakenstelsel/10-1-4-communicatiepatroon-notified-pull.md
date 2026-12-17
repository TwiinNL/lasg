---
title: "10.1.4 | Communicatiepatroon: Notified Pull"
slug_ta: "10-1-4-communicatiepatroon-notified-pull"
weight: 104
parent: "10-1-kern-volume-0a-communicatiepatroon-overview"
ancestors: ["10-technische-kern", "10-1-kern-volume-0a-communicatiepatroon-overview"]
prev: "10-1-3-communicatiepatroon-push"
next: "10-2-kern-volume-0b-generieke-functies"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-1-4-communicatiepatroon-notified-pull.md"
stelselversie: "2.0.0"
---
## Use case

Vanuit Twiin zijn verschillende communicatiepatronen beschreven voor gegevensuitwisseling, hieronder staat een use case beschreven die van het communicatiepatroon Notified Pull gebruik zou kunnen maken. Dit is een invulling van 'Gericht beschikbaar stellen'

> [!INFO]
> Een cliënt is doorverwezen door een zorgverlener voor een onderzoek bij een zorgverlener in een andere zorgaanbieder. Zodra het onderzoek is uitgevoerd, brengt de uitvoerende zorgverlener de aanvragende zorgverlener op de hoogte dat de gegevens op te halen zijn.

Communicatiepatroon Notified Pull biedt een oplossing voor de 'juridische push', waarbij gegevens van de ene organisatie aan de andere worden beschikbaar worden gemaakt. Dit is bijvoorbeeld het geval bij een verwijzing, een second opinion of een overdracht. De Notified Pull-transactie verwacht dat bij de ontvangende organisatie zorgvuldig wordt geselecteerd door de verzendende organisatie. Deze actie bevestigt de geneeskundige behandelingsovereenkomst/behandelrelatie tussen de cliënt en de toekomstige zorgaanbieder/zorgverlener en kan worden gezien als een 'veronderstelde toestemming'. De cliënt is op de hoogte van de nieuwe behandelingsovereenkomst/behandelrelatie en begrijpt daarom dat zijn medische gegevens voor de andere partij beschikbaar gemaakt worden.

De Notified Pull zal een ontvangende organisatie op de hoogte stellen van medische dossiers die klaar zijn om te worden opgehaald. De ontvangende organisatie ontvangt alleen op eigen voorwaarden door te bepalen hoe en wanneer de Pull-operaties worden uitgevoerd die door de verzendende organisatie zijn voorgesteld.

## Applicatiediagram

![10.1.4 Communicatiepatroon Notified Pull.bmp](/images/ta200/6e86a491-10.1.4-Communicatiepatroon-Notified-Pull.jpg)

Het communicatiepatroon Notified Pull beschrijft een mechanisme waarbij een notificatie wordt verstuurd vanuit de EPD-Verzender naar de EPD-Ontvanger, waarna de ontvangende partij de betreffende gegevens gericht kan ophalen bij de verzendende partij.

Het applicatiediagram geeft op hoofdlijnen een overzicht van de betrokken applicatierollen en de gegevensstromen tussen deze rollen. Hierbij worden twee partijen onderscheiden: een verzendende en een ontvangende partij. De verzendende partij beschikt over een EPD-Verzender en een GTK Verzender. De ontvangende partij beschikt over een EPD-Ontvanger en een GTK Ontvanger.

De gegevensuitwisseling begint wanneer de EPD-Verzender een notificatie verstuurt naar de GTK Verzender. De GTK Verzender stuurt deze notificatie door naar de GTK Ontvanger, dat de notificatie vervolgens aflevert bij de EPD-Ontvanger.

Op basis van de ontvangen notificatie kan de EPD-Ontvanger een verzoek indienen om de betreffende gegevens op te halen. Dit verzoek wordt via de GTK Ontvanger doorgestuurd naar de GTK Verzender, dat het verzoek vervolgens doorgeeft aan de EPD-Verzender. Na de benodigde controles kunnen de gevraagde gegevens via de omgekeerde route worden teruggeleverd aan de EPD-Ontvanger.

Om deze gegevensuitwisseling mogelijk te maken, zijn verschillende generieke functies nodig, waaronder identificatie, authenticatie, autorisatie, logging, adressering en netwerkbeveiliging.

Het diagram beschrijft het communicatiepatroon op hoofdlijnen en schrijft geen specifieke technische implementatie voor. Afhankelijk van de gekozen architectuur kunnen de generieke functies worden belegd binnen het EPD, het GTK of een centrale gemeenschappelijke voorziening. De generieke functies zijn afzonderlijk weergegeven om te benadrukken dat deze noodzakelijk zijn voor een veilige en gecontroleerde gegevensuitwisseling. Dit betekent niet dat deze functies als afzonderlijke componenten geïmplementeerd moeten worden.

## Benodigde generieke functies

Voor de notified pull zijn de volgende generieke functies nodig:

* [10.2.1 \| Generieke functie - Identificatie en Authenticatie](/afsprakenstelsel/10-2-1-generieke-functie-identificatie-en-authenti/)

* [10.2.2 \| Generieke functie - Autorisatie](/afsprakenstelsel/10-2-2-generieke-functie-autorisatie/)

* [10.2.4 \| Generieke functie - Logging](/afsprakenstelsel/10-2-4-generieke-functie-logging/)

* [10.2.5 \| Generieke functie - Adressering](/afsprakenstelsel/10-2-5-generieke-functie-adressering/)

* [10.2.6 \| Generieke functie - Routering (Trial)](/afsprakenstelsel/10-2-6-generieke-functie-routering/)

* [10.2.8 \| Generieke functie - Netwerkbeveiliging](/afsprakenstelsel/10-2-8-generieke-functie-netwerkbeveiliging/)
