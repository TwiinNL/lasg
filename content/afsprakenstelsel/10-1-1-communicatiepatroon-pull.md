---
title: "10.1.1 | Communicatiepatroon: Pull"
slug_ta: "10-1-1-communicatiepatroon-pull"
weight: 101
parent: "10-1-kern-volume-0a-communicatiepatroon-overview"
ancestors: ["10-technische-kern", "10-1-kern-volume-0a-communicatiepatroon-overview"]
prev: "10-1-kern-volume-0a-communicatiepatroon-overview"
next: "10-1-2-communicatiepatroon-indexed-pull"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-1-1-communicatiepatroon-pull.md"
stelselversie: "2.0.0"
---
## Use case

Vanuit Twiin zijn verschillende communicatiepatronen beschreven voor gegevensuitwisseling, hieronder staat een use case beschreven die van het communicatiepatroon Pull gebruik zou kunnen maken. Dit is een invulling van 'Gericht bevragen'.

> [!INFO]
> Een cliënt onder behandeling bij een specialist geeft aan dat er reeds een specifieke type dataset van hem/haar beschikbaar is bij een andere zorgaanbieder. De zorgverlener wil direct die gegevens ophalen bij die specifieke zorgaanbieder.

De 'gerichte bevraging' biedt een oplossing voor de 'juridische pull'", waarbij gegevens door de raadplegende organisatie bij de beschikbaarstellende organisatie kan worden opgevraagd. Van de raadplegende organisatie wordt verwacht dat alleen gegevens opgevraagd worden die noodzakelijk zijn in de context. Van de beschikbaarstellende organisatie wordt verwacht dat alleen gegevens worden opgeleverd waar expliciete toestemming van de cliënt voor is gegeven.

## Applicatiediagram

![10.1.1 Communicatiepatroon Pull.bmp](/images/ta200/bdf85dbb-10.1.1-Communicatiepatroon-Pull.bmp)

Het communicatiepatroon Pull beschrijft een mechanisme waarbij de EPD Vrager een verzoek om gegevens indient bij de [GTK](/afsprakenstelsel/begrip-gtk/) Vrager waarop het is aangesloten. Hoe deze communicatie tussen het EPD en het GTK precies plaatsvindt, valt buiten de scope van Twiin.

De GTK Vrager maakt gebruik van de beschikbare generieke functies, waaronder identificatie, authenticatie, lokalisatie en adressering, om te bepalen waar het verzoek naartoe moet worden gestuurd. Vervolgens stuurt de GTK Vrager het verzoek door naar de GTK Antwoorder.

De GTK Antwoorder maakt gebruik van de generieke functies om onder andere de medische autorisatie en cliënttoestemming te controleren. Na deze controles wordt het verzoek doorgestuurd naar de EPD Antwoorder. Hoe deze communicatie tussen het GTK en het EPD precies plaatsvindt, valt buiten de scope van Twiin.

De EPD Antwoorder levert de gevraagde gegevens aan de GTK Antwoorder, waarna de GTK Antwoorder de gegevens terugstuurt naar de GTK Vrager. De GTK Vrager geeft de ontvangen gegevens vervolgens door aan de EPD Vrager. Ook voor deze gegevensoverdracht tussen het GTK en het EPD geldt dat de precieze invulling buiten de scope van Twiin valt.

Gedurende de gegevensuitwisseling ondersteunen de generieke functies voor logging en netwerkbeveiliging een veilige en herleidbare afhandeling van het verzoek en de bijbehorende gegevensoverdracht.

## Benodigde generieke functies

Voor de geïndexeerde uitwisseling zijn de volgende generieke functies nodig:

* [10.2.1 \| Generieke functie - Identificatie en Authenticatie](/afsprakenstelsel/10-2-1-generieke-functie-identificatie-en-authenti/)

* [10.2.2 \| Generieke functie - Autorisatie](/afsprakenstelsel/10-2-2-generieke-functie-autorisatie/)

* [10.2.3 \| Generieke functie - Toestemming](/afsprakenstelsel/10-2-3-generieke-functie-toestemming/)

* [10.2.4 \| Generieke functie - Logging](/afsprakenstelsel/10-2-4-generieke-functie-logging/)

* [10.2.5 \| Generieke functie - Adressering](/afsprakenstelsel/10-2-5-generieke-functie-adressering/)

* [10.2.7 \| Generieke functie - Lokalisatie](/afsprakenstelsel/10-2-7-generieke-functie-lokalisatie/)

* [10.2.8 \| Generieke functie - Netwerkbeveiliging](/afsprakenstelsel/10-2-8-generieke-functie-netwerkbeveiliging/)
