---
title: "5.2 | Vertrouwen: Authenticatie"
slug_ta: "5-2-vertrouwen-authenticatie"
weight: 50
parent: "5-vertrouwensmodel"
ancestors: ["5-vertrouwensmodel"]
prev: "5-1-vertrouwen-identificatie"
next: "5-3-vertrouwen-autorisatie"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/5-2-vertrouwen-authenticatie.md"
stelselversie: "2.0.0"
---
![2025-1117-Banner-Authenticatie-Afsprakenstelsel.png](/images/ta200/cadb833a-2025-1117-Banner-Authenticatie-Afsprakenstelsel.png)

Authenticatie betreft de verificatie van een bepaalde bewering. In het kader van authenticatie als vertrouwensfunctie is met authenticatie nu bedoeld de verificatie van een beweerde identiteit. Met identificatiemiddelen kan een persoon of organisatie duidelijk maken aan een ander wie hij is en dat hij het echt is. Het is gericht op het creëren van gewaarborgd vertrouwen bij een ander.

Na het elektronisch identificeren volgt een bevestiging van de echtheid van een aan een ander opgegeven of kenbaar gemaakte identiteit. De bevestiging die de vertrouwende partij ontvangt, is veelal afkomstig van een derde partij die de identiteit op echtheid heeft gecontroleerd en vastgelegd. Authenticatie is het proces dat bevestiging mogelijk maakt.

**Verantwoordelijkheden**

Voor het veilig delen van medische gegevens via een uitwisselingsinfrastructuur moeten zorgaanbieders en ook zorgverleners zich authenticeren. Daarnaast is het belangrijk het toegangsbeleid tot medische gegevens in te richten en te beheren:

* De zorgaanbieder moet zorgdragen voor passende beveiliging en bescherming van de persoonsgegevens die hij verwerkt.

* De zorgaanbieder moet zorgen dat de digitale toepassing die toegang geeft tot persoonsgegevens op passende wijze beveiligd is en een voldoende betrouwbaarheidsniveau van authenticatie kent.

Bij uitwisseling tussen zorgaanbieders is de brondossierhouder voor bovenstaande zaken verantwoordelijk. De geheimhoudingsplicht rust op de dossierhouder. Daarom is het van belang dat deze met grote zekerheid weet wie hij toestaat gegevens te verwerken. Daarnaast vereist de wet dat het verwerken van persoonsgegevens goed beveiligd plaatsvindt. Authenticatie op het juiste betrouwbaarheidsniveau is daarmee een eis van passende beveiliging. Als het gaat om gegevens waarop het medisch beroepsgeheim van de zorgverlener rust, verlangt de Autoriteit Persoonsgegevens (AP) het 'hoogste' betrouwbaarheidsniveau ([eIDAS](/afsprakenstelsel/7-juridische-context/) niveau hoog, in lijn met de uitvoeringsverordening (EU) 2015/1502).

**Betrouwbaarheid**

De betrouwbaarheid van het identificatiemiddel wordt onder meer bepaald door:

* de koppeling tussen persoonsidentificatiegegevens met de persoon

* het uitgifteproces van een elektronisch identificatiemiddel

* het beheer van het middel

* de gebruikte techniek

* de inrichting van het authenticatieproces

Hoe veiliger het authenticatiemechanisme, hoe hoger het betrouwbaarheidsniveau van de authenticatie.

**Authenticeren zorgaanbieders**

Voor het authenticeren van zorgaanbieders (en hun systemen) is geen concrete technische invulling van de norm van een hoog betrouwbaarheidsniveau die volgt uit wet- en regelgeving. Voor organisaties is nu het systeem eHerkenning ingericht. Dit systeem heeft het hoogste betrouwbaarheidsniveau op basis van multi-factorauthenticatie. Deze vorm van authenticatie kan echter niet autonoom worden uitgevoerd voor een systeem, omdat voor authenticatie met een tweede factor is altijd een persoon nodig is. Dit maakt het onwerkbaar bij gegevensuitwisseling, met name bij de organisatie die informatie ontvangt en de organisatie die geraadpleegd wordt. Het is kortom niet mogelijk om zorgaanbieders te authenticeren op basis van eIDAS hoog betrouwbaarheidsniveau.

**Ontwikkelingen**

Er zijn verschillende nieuwe technologische ontwikkelingen die betrouwbaar zijn en toegepast zouden kunnen worden (al voldoen deze niet aan eIDAS hoog betrouwbaarheidsniveau, in de zin dat systemen niet autonoom kunnen deelnemen aan een gegevensuitwisseling), zoals PKIo-middelen (eHerkenning, UZI-servercertificaten) of verifiable credentials. Ook hier geldt dat de betrouwbaarheid van het identificatiemiddel voor organisaties/systemen wordt bepaald door onder meer de koppeling tussen identificatiegegevens met de organisatie, het uitgifteproces van een elektronisch identificatiemiddel, het beheer van het middel, de gebruikte techniek en de inrichting van het authenticatieproces. Hoe veiliger het authenticatiemechanisme is, hoe hoger het betrouwbaarheidsniveau van de authenticatie.

Er is een norm in ontwikkeling, NEN 7518, over identificatie en authenticatie. Daarnaast is er een Wetsvoorstel identificatie en authenticatie in de zorg (Wet Diaz) in behandeling. Twiin volgt de ontwikkelingen en zodra passende identificatiemiddelen beschikbaar komen, zullen die een plek krijgen in het Twiin Afsprakenstelsel.

| **Vereiste** | **Wie is (verwerkings)verantwoordelijk** **Dossierhouder of dossierraadpleger/-ontvanger** | **Invulling Twiin** | **Toelichting** |
|---|---|---|---|
| Zorgaanbieders moeten elkaars identiteit met zekerheid kunnen vaststellen. | Beide | Identiteit van de zorgaanbieder: URA | De communicerende zorgaanbieders dienen als identificatie het UZI-register Abonneenummer (URA) gebruiken. De authenticatie van deze identiteit kan nog niet (altijd) op een hoog niveau plaatsvinden, slechts het op Twiin aangesloten GTK kan geauthenticeerd worden op basis van een PKIo-servercertificaat. |
| Zorgaanbieders moeten de voor de uitwisseling verantwoordelijke zorgverlener met zekerheid kunnen identificeren. | *Bij raadpleegbaar maken\*:* De raadplegende zorgaanbieder moet zijn eigen gebruiker identificeren en authenticeren ([NEN 7510](/afsprakenstelsel/7-juridische-context/)). De dossierhouder moet de identiteit kunnen controleren (d.m.v. een cryptografisch bewijs als een elektronische handtekening, volgens [NEN 7512](/afsprakenstelsel/7-juridische-context/)). *Bij verzenden\*:* De verzendende partij moet zijn eigen gebruiker identificeren en authenticeren (NEN 7510). De dossierontvanger moet de identiteit kunnen controleren (d.m.v. een cryptografisch bewijs als een elektronische handtekening, volgens NEN 7512). | *Bij raadpleegbaar maken:* De dossierraadpleger dient zijn eigen gebruikers te authenticeren op eIDAS hoog betrouwbaarheidsniveau. De authenticatie van de gebruikers door het Twiin-netwerk heen is nog niet mogelijk. Door het nog ontbreken van landelijke afspraken over cryptografisch bewijs hiervan/ ondertekening wordt dit door Twiin nog niet vereist. De dossierhouder kan de externe gebruiker daarmee wel identificeren maar niet met zekerheid (authenticeren). *Bij verzenden:* De dossierhouder dient zijn eigen gebruikers te authenticeren op eIDAS hoog betrouwbaarheidsniveau. De authenticatie van de gebruikers door het Twiin-netwerk heen is nog niet mogelijk. Door het nog ontbreken van landelijke afspraken over cryptografisch bewijs hiervan / ondertekening wordt dit door Twiin nog niet vereist. Op welke manier en met welk betrouwbaarheidsniveau deze ondertekening moet plaats vinden hangt ook af van de NEN 7512 risicoklasse waar de betreffende gegevensuitwisseling onder valt. De dossierontvanger kan de externe gebruiker daarmee wel identificeren maar niet met zekerheid (authenticeren). | NEN 7512:2022 bepaalt het volgende: "Authenticatie van gebruikers van uit te wisselen persoonlijke gezondheidsinformatie moet in overeenstemming met eIDAS zijn, waarbij het betrouwbaarheidsniveau 'hoog' moet worden gebruikt." Dit betekent dat de initiërende gebruiker geauthenticeerd moet worden. Ondertekening van het uitgewisselde is ook verplicht (NEN 7512:2022): "Ondertekening bij uitwisseling dient twee doelen. Ten eerste de toegenomen zekerheid omtrent de integriteit van de uitgewisselde gegevens en ten tweede de zekerheid omtrent de afzender. Immers, veel instellingen hebben grote hoeveelheden medewerkers en voorkomen behoort te worden dat een niet daartoe geautoriseerde medewerker de indruk kan wekken dat een onjuiste uitwisseling eigenlijk een goede uitwisseling is." Ondertekening van gegevens is bedoeld voor de ontvanger. De ontvanger is op basis van NEN 7512:2022 gehouden om de ondertekening te controleren, dus bij raadplegen de dossierhouder en bij verzenden de dossierontvanger. De risicoklasse van de uitwisseling bepaalt welk betrouwbaarheidsniveau vereist is voor de handtekening. |

\* Verzenden en raadpleegbaar maken verwijzen naar de twee typen gegevensuitwisselingen. De [communicatiepatronen](/afsprakenstelsel/10-1-kern-volume-0a-communicatiepatroon-overview/) zoals uitgewerkt in de technische kern kunnen worden onderverdeeld in deze twee typen.
