---
title: "10.1.3 | Communicatiepatroon:  Push"
slug_ta: "10-1-3-communicatiepatroon-push"
weight: 103
parent: "10-1-kern-volume-0a-communicatiepatroon-overview"
ancestors: ["10-technische-kern", "10-1-kern-volume-0a-communicatiepatroon-overview"]
prev: "10-1-2-communicatiepatroon-indexed-pull"
next: "10-1-4-communicatiepatroon-notified-pull"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-1-3-communicatiepatroon-push.md"
stelselversie: "2.0.0"
---
## Use case

Vanuit Twiin zijn verschillende communicatiepatronen beschreven voor gegevensuitwisseling. Hieronder staat een use case beschreven, waarin van het communicatiepatroon Push gebruik kan worden gemaakt. Dit is een invulling van 'Gericht Verzenden'.

> [!INFO]
> Een zorgverlener besluit de cliënt die op dat moment bij hem/haar op bezoek is door te verwijzen. De zorgverlener stuurt bij de verwijzing direct de gegevens mee die hij/zij acht van belang te zijn bij de voortzetting van de behandeling.

## Applicatiediagram

![10.1.3 Communicatiepatroon Push.bmp](/images/ta200/c828e720-10.1.3-Communicatiepatroon-Push.bmp)

Het communicatiepatroon Push beschrijft een mechanisme waarbij gegevens vanuit de EPD-Verzender, via de GTK Verzender en de GTK Ontvanger, worden verstuurd naar de EPD-Ontvanger.

Om deze gegevensuitwisseling mogelijk te maken, zijn verschillende generieke functies nodig, waaronder identificatie, authenticatie, autorisatie, logging, adressering en netwerkbeveiliging.

De beschreven inrichting is een mogelijke, maar niet noodzakelijkerwijs de enige manier om dit communicatiepatroon te realiseren. De verantwoordelijkheden voor de generieke functies kunnen, afhankelijk van de gekozen architectuur, worden belegd bij het EPD, het GTK of een centrale gemeenschappelijke voorziening.

De generieke functies zijn in het diagram afzonderlijk weergegeven om te benadrukken dat deze noodzakelijk zijn voor een veilige en gecontroleerde gegevensuitwisseling. Dit betekent niet dat deze functies ook als afzonderlijke componenten geïmplementeerd moeten worden.

## Benodigde generieke functies

Voor de geïndexeerde uitwisseling zijn de volgende generieke functies nodig:

* [10.2.1 \| Generieke functie - Identificatie en Authenticatie](/afsprakenstelsel/10-2-1-generieke-functie-identificatie-en-authenti/)

* [10.2.2 \| Generieke functie - Autorisatie](/afsprakenstelsel/10-2-2-generieke-functie-autorisatie/)

* [10.2.4 \| Generieke functie - Logging](/afsprakenstelsel/10-2-4-generieke-functie-logging/)

* [10.2.5 \| Generieke functie - Adressering](/afsprakenstelsel/10-2-5-generieke-functie-adressering/)

* [10.2.8 \| Generieke functie - Netwerkbeveiliging](/afsprakenstelsel/10-2-8-generieke-functie-netwerkbeveiliging/)
