---
title: "10 | Technische kern"
slug_ta: "10-technische-kern"
weight: 99
parent: "ta200"
ancestors: []
prev: "9-3-validatievoorwaarden-gtk"
next: "10-1-kern-volume-0a-communicatiepatroon-overview"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-technische-kern.md"
stelselversie: "2.0.0"
---
De Technische kern vormt het generieke, technische en herbruikbare deel voor databeschikbaarheid. Softwareleveranciers en zorgpartijen vinden hier alle technische specificaties, communicatiepatronen en transacties die nodig zijn om zorgapplicaties op elkaar aan te sluiten. Deze generieke bouwblokken voorkomen dat partijen voor elke zorgtoepassing opnieuw het wiel uitvinden. De implementatiewijzers van de zorgtoepassingen van Twiin zijn gebaseerd op deze generieke kern.

## Conceptueel metamodel

> [!INFO]
> Het metamodel beschrijft de componenten waaruit de technische kern is opgebouwd en welke onderlinge relaties er kunnen zijn. Het metamodel van de technische kern bevat geen afspraken, maar is toegevoegd voor een juiste interpretatie van de technische kern.

### Componenten van de technische kern

| **Component** | **Korte omschrijving** | **Uitgewerkt in volume** |
|---|---|---|
| Communicatiepatroon | Een communicatiepatroon beschrijft hoe gegevens worden uitgewisseld tussen zorgpartijen vanuit organisatorisch-juridisch (technologie-agnostisch) en technisch oogpunt. De functionele use case (een toepassing) zal bepalen welk of welke communicatiepatronen gebruikt moeten worden. | [Volume 0a](/afsprakenstelsel/10-1-kern-volume-0a-communicatiepatroon-overview/) (functioneel overzicht) en [volume 1a](/afsprakenstelsel/10-3-kern-volume-1a-twiin-technical-agreements-cp/) (technische uitwerking) |
| Generieke functie | Een generieke functie is een basisfunctionaliteit die zorgbreed nodig is voor elektronische gegevensuitwisseling en/of in meerdere toepassingen gebruikt wordt. | [Volume 0b](/afsprakenstelsel/10-2-kern-volume-0b-generieke-functies/) (functioneel overzicht) en [volume 1b](/afsprakenstelsel/10-3-kern-volume-1a-twiin-technical-agreements-cp/)(technische uitwerking) |
| TA | Een Technical Agreement (TA) beschrijft de technische afspraken die gemaakt moeten worden om een bepaalde uitwisseling te kunnen implementeren. Voor de implementatie van een functionele use case waarin een bepaald communicatiepatroon wordt gebruikt, moeten meerdere TA's worden gevolgd, waaronder de TA's van de benodigde generieke functies.

> [!INFO]
> Een functionele use case waarin de cliënt vanuit zorgaanbieder A verwezen wordt naar zorgaanbieder B en dat daarvoor een dossier bij de laatste moet belanden kan geïmplementeerd worden met het communicatiepatroon 'gericht beschikbaar stellen' (maar ook met het communicatiepatroon 'verzenden'). Om een implementatie te doen van het het uitwisselingen van het dossier tussen zorgaanbieder A en B via het communicatiepatroon gericht beschikbaar stellen zullen meerdere TA's geïmplementeerd worden, zoals bijvoorbeeld de TA voor authenticatie, de TA voor het verzenden en ontvangen van een notificatie, de TA voor het raadplegen van het dossier en de TA voor het implementeren van een veilig netwerk. Het kan zijn dat er meerdere varianten van een TA worden ontwikkeld. Bijvoorbeeld: een authenticatie kan gedaan worden op basis van SAML2, maar ook met OpenID Connect. Berichtuitwisseling kan Service Oriented (SOAP) of Resource Oriented (RESTful) plaatsvinden. Deze keuzes leiden tot een verschillende implementatie van technologie. In het Twiin Afsprakenstelsel worden deze keuzes vastgelegd. | [Volume 1a](/afsprakenstelsel/10-3-kern-volume-1a-twiin-technical-agreements-cp/) (communicatiepatronen) en [volume 1b](/afsprakenstelsel/10-4-kern-volume-1b-technical-agreements-gf/) (generieke functies)          |

| TTA | Twiin Technical Agreement (TTA): Het komt voor dat er TA's zijn ontwikkeld maar dat deze nog niet (geheel) aansluiten bij het vertrouwensmodel van Twiin. TTA's zijn technische afspraken die aanvullende afspraken bevat die in lijn liggen met het Twiin Vertrouwensmodel. Ook kan het zijn dat er een TTA is waar er nog helemaal geen (landelijke) invulling is gegeven aan een bepaald aspect van een gegevensuitwisseling en heeft Twiin hier noodzakelijkerwijs zelf keuzes moeten maken. Het is mogelijk dat een TA in verschillende technische alternatieven wordt uitgewerkt, zoals SOAP of FHIR. | [Volume 1a](/afsprakenstelsel/10-3-kern-volume-1a-twiin-technical-agreements-cp/) (communicatiepatronen) en [volume 1b](/afsprakenstelsel/10-4-kern-volume-1b-technical-agreements-gf/) (generieke functies) |
| Transactie | Transacties beschrijven de berichten benodigd voor de communicatie tussen Gevalideerde Twiin Knooppunten onderling of tussen Gevalideerde Twiin Knooppunten en gemeenschappelijke voorzieningen. De term transactie komt van de methodologie die ook in de Intergrating the Healthcare Enterprise (IHE) profielen wordt gebruikt. Eén transactie kan 1 of meerdere berichten bevatten, b.v. een vraag en antwoord. | [Volume 2a](/afsprakenstelsel/10-5-kern-volume-2a-transactions-cp/) (communicatiepatronen) en [volume 2b](/afsprakenstelsel/10-6-kern-volume-2b-transactions-gf/) (generieke functies) |
| Content | (Meta)data die nodig is om een bericht te implementeren. Denk bijvoorbeeld aan codelijsten of informatiestandaarden. | [Volume 3](/afsprakenstelsel/10-7-kern-volume-3-content/) (content) |

### Relaties tussen de componenten

De hierboven beschreven componenten vormen samen het metamodel van de technische kern. Het onderstaande diagram geeft de onderlinge relaties weer.
![](/images/ta200/64bc9f18-Metamodel-technische-kern.drawio.png)

## Documentatiestructuur: de vier volumes

Het metamodel beschrijft de componenten en hun onderlinge relaties. De documentatie werkt deze uit in vier volumes: van de conceptuele beschrijving en technische afspraken tot de transacties en content.

### Overzicht van de volumes

De documentatie is verdeeld in vier gelaagde volumes:

* Volume 0 (Conceptueel): De functionele uitleg van communicatiepatronen en generieke functies voor architecten en adviseurs.

* Volume 1 (Afspraken): De technische ontwerpeisen en stelselafspraken tussen knooppunten (GTK's).

* Volume 2 (Transacties): De gedetailleerde berichtspecificaties en koppelvlakken voor softwareontwikkelaars.

* Volume 3 (Content): De overkoepelende informatiemodellen, terminologie en codelijsten.

### Toelichting per volume

* Volume 0a bevat een functioneel overzicht van de communicatiepatronen die gebruikt kunnen worden bij gegevensuitwisseling en, in Volume 0b, de generieke functies die daarbij (mogelijk) nodig zijn. Dit volume is voor een breed publiek (informatiemanagers, architecten) geschreven in het Nederlands. Er zijn vier typen communicatiepatronen die een technische invulling zijn van de twee manieren van gegevens uitwisselen: [verzenden en raadpleegbaar maken](/afsprakenstelsel/5-vertrouwensmodel/#twee-typen-communicatiepatronen). In de technische kern worden deze manieren van gegevens uitwisselen op een generieke manier beschreven. Een zorgtoepassing (in het Twiin Afsprakenstelsel) kiest welk communicatiepatroon het best geschikt is voor de betreffende use case(s). Afhankelijk van het type communicatiepatroon en de gekozen technische uitwerking (in volume 1) gelden andere voorwaarden voor validatie. Een communicatiepatroon beschrijft puur de vorm/volgorde van acties in een gegevensuitwisseling, maar dient ondersteund te worden door zogenaamde generieke functies, zoals identificatie en authenticatie (van zorgverleners, zorgaanbieders en hun informatiesystemen), autorisatie, logging en toestemming.

* Volume 1a bevat de technische uitwerking in Twiin Technical Agreements (de Twiin Technische Afspraken) van de communicatiepatronen tussen de GTK's (Gevalideerde Twiin Knooppunten).Let op dat er voor voor één communicatiepatroon meerdere technische uitwerkingen kunnen bestaan, zoals [SOAP](https://en.wikipedia.org/wiki/SOAP)of [REST](https://en.wikipedia.org/wiki/REST). Volume 1b bevat de technische afspraken voor de uitwerking van de generieke functies. Dit volume is bestemd voor ontwerpers en solution architecten voor een internationale doelgroep en daarom geschreven in het Engels. Een technische uitwerking van een communicatiepatroon of generieke functie kan (als dit al voldoende is uitgewerkt) een Programma van Eisen (PvE) bevatten. Deze PvE's zijn (nog) in het Nederlands geschreven.

* Volume 2 bevat de gedetailleerde technische beschrijvingen van de berichten/transacties die in de communicatiepatronen (volume 2a) of generieke functies (volume 2b) worden gebruikt. Dit volume is van toepassing bij ontwikkeling en implementatie en is daarom geschreven in het Engels.

* Volume 3 bevat de content, zoals bijvoorbeeld metadata, die overkoepelend geldt voor de zorgtoepassingen. Dit volume is van toepassing bij implementatie, wanneer informatiestandaarden, metadata en codelijsten worden toegepast. De taal sluit aan bij de gebruikte informatiestandaarden en brondocumentatie en kan Nederlands of Engels zijn.

## **Eisen**

De kern bevat eisen voor de generieke functies. Deze zijn niet per definitie van toepassing bij een zorgtoepassing. Per zorgtoepassing wordt bepaald aan welke eisen moet worden voldaan. Dit zullen generieke en zorgtoepassing specifieke eisen zijn.

> [!SUCCESS]
> **Statement**
>
> Twiin volgt de ontwikkelingen op het vlak van [Generieke Functies](https://www.generiekefuncties.nl/) en NEN-normeringen als onderdeel van de Wegiz. Twiin sluit aan op de keuzes die op landelijk niveau worden gemaakt en neemt deze op in het Twiin Afsprakenstelsel. Daarnaast volgt Twiin EHDS en sluit hierbij aan.
