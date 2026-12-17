---
title: "10.1.2 | Communicatiepatroon: Indexed Pull"
slug_ta: "10-1-2-communicatiepatroon-indexed-pull"
weight: 102
parent: "10-1-kern-volume-0a-communicatiepatroon-overview"
ancestors: ["10-technische-kern", "10-1-kern-volume-0a-communicatiepatroon-overview"]
prev: "10-1-1-communicatiepatroon-pull"
next: "10-1-3-communicatiepatroon-push"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-1-2-communicatiepatroon-indexed-pull.md"
stelselversie: "2.0.0"
---
## Use case

Vanuit Twiin zijn verschillende communicatiepatronen beschreven voor gegevensuitwisseling. Hieronder staat een use case beschreven, waarin van het communicatiepatroon Index Pull gebruik kan worden gemaakt. Dit is een invulling van 'Ongericht Bevragen'.

> [!INFO]
> Een uroloog in ziekenhuis A wil alle reeds bekende labuitslagen van de patiënt die bij haar onder behandeling is opvragen, om hiermee een zo compleet mogelijk dossier voor de patiënt op te bouwen.

## Applicatiediagram

![image-20260521-132414.png](/images/ta200/6b58e780-10.1.2-Communicatiepatroon-Indexed-Pull.jpg)

Het communicatiepatroon Indexed Pull beschrijft een mechanisme waarbij de EPD Vrager eerst een overzicht van beschikbare gegevens (tijdlijn) opvraagt en vervolgens op basis van dit overzicht gericht gegevens kan ophalen bij de EPD Antwoorder.

Het diagram beschrijft op hoofdlijnen hoe deze gegevensuitwisseling verloopt. In de verdere uitwerking van de technische kern wordt aan de hand van transactiediagrammen beschreven hoe dit communicatiepatroon technisch gerealiseerd kan worden. De beschreven inrichting is een mogelijke, maar niet noodzakelijkerwijs de enige manier om dit communicatiepatroon te realiseren.

De gegevensuitwisseling begint wanneer de EPD Vrager een verzoek om een tijdlijn indient bij de GTK Vrager. De GTK Vrager maakt gebruik van de generieke functies, waaronder lokalisatie en adressering, om te bepalen bij welke zorgaanbieders gegevens van de cliënt beschikbaar zijn en hoe deze bereikbaar zijn. Hiervoor kan gebruik worden gemaakt van een lokalisatievoorziening, zoals Mitz, en een adresseringsvoorziening, zoals ZORG-AB.

Vervolgens stuurt de GTK Vrager het verzoek om de tijdlijn door naar de GTK Antwoorder van de betreffende zorgaanbieder. De GTK Antwoorder maakt gebruik van de generieke functies om onder andere de medische autorisatie en cliënttoestemming te controleren, op basis van de afspraken die voor de betreffende use case gelden. Wanneer aan de voorwaarden is voldaan, wordt het verzoek doorgestuurd naar de EPD Antwoorder.

De EPD Antwoorder levert de beschikbare metadata terug via de GTK Antwoorder en de GTK Vrager aan de EPD Vrager. Op basis van deze metadata kan de EPD Vrager een tijdlijn met beschikbare gegevens aan de gebruiker presenteren.

Vanuit deze tijdlijn kan de gebruiker vervolgens gericht gegevens opvragen. De EPD Vrager dient hiervoor een dataverzoek in bij de GTK Vrager, dat het verzoek doorstuurt naar de betreffende GTK Antwoorder. De GTK Antwoorder controleert opnieuw de medische autorisatie en cliënttoestemming conform de afspraken voor de betreffende use case. Wanneer aan de voorwaarden is voldaan, wordt het dataverzoek doorgestuurd naar de EPD Antwoorder. De gevraagde gegevens worden vervolgens via de GTK Antwoorder en de GTK Vrager teruggeleverd aan de EPD Vrager.

Gedurende de gegevensuitwisseling ondersteunen de generieke functies voor authenticatie, identificatie, autorisatie, toestemming, lokalisatie, adressering, logging en netwerkbeveiliging een veilige en gecontroleerde afhandeling van de verzoeken en gegevensoverdracht.

De generieke functies zijn in het diagram afzonderlijk weergegeven om te benadrukken dat deze noodzakelijk zijn voor de gegevensuitwisseling. Afhankelijk van de gekozen architectuur kunnen deze functies worden geïmplementeerd binnen het EPD, het GTK of een centrale gemeenschappelijke voorziening. Dit betekent niet dat de generieke functies als afzonderlijke componenten gerealiseerd moeten worden.

## Benodigde generieke functies

Voor de geïndexeerde uitwisseling zijn de volgende generieke functies nodig:

* [10.2.1 \| Generieke functie - Identificatie en Authenticatie](/afsprakenstelsel/10-2-1-generieke-functie-identificatie-en-authenti/)

* [10.2.2 \| Generieke functie - Autorisatie](/afsprakenstelsel/10-2-2-generieke-functie-autorisatie/)

* [10.2.3 \| Generieke functie - Toestemming](/afsprakenstelsel/10-2-3-generieke-functie-toestemming/)

* [10.2.4 \| Generieke functie - Logging](/afsprakenstelsel/10-2-4-generieke-functie-logging/)

* [10.2.5 \| Generieke functie - Adressering](/afsprakenstelsel/10-2-5-generieke-functie-adressering/)

* [10.2.7 \| Generieke functie - Lokalisatie](/afsprakenstelsel/10-2-7-generieke-functie-lokalisatie/)

* [10.2.8 \| Generieke functie - Netwerkbeveiliging](/afsprakenstelsel/10-2-8-generieke-functie-netwerkbeveiliging/)
