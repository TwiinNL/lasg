---
title: "4.5 | Fysieke architectuur"
slug_ta: "4-5-fysieke-architectuur"
weight: 55
parent: "4-architectuur"
ancestors: ["4-architectuur"]
prev: "4-4-logische-architectuur"
next: "5-vertrouwensmodel"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/4-5-fysieke-architectuur.md"
stelselversie: "2.0.0"
---
De fysieke architectuur beschrijft de uitvoerbare elementen waarmee de oplossing bereikt kan worden. Twiin maakt zelf geen fysieke oplossingen als het gaat om applicaties of technische infrastructuur - dat is aan de leveranciers van oplossingen. Twiin legt de specificaties vast waaraan de oplossingen moeten voldoen.

Dit onderdeel wordt gebruikt om in te gaan op de producten van Twiin of de ingerichte structuren die bestaan in de samenwerking van de Twiin Organisatie.

## Structuur afsprakenstelsel

Twiin sluit aan bij het interoperabiliteitsmodel. In onderstaande weergave is inzichtelijk gemaakt hoe de lagen van het Nictiz-model en de indeling van het afsprakenstelsel samenhangen.
![Twiin-Lagenmodel.png](/images/ta200/6535a037-Twiin-Lagenmodel.png)

## Solution architectuur

### Technische kern: generiek

De technische uitwerking van de communicatiepatronen, de transactieschema's en de transacties zijn ondergebracht in het onderdeel [10 \| Technische kern](/afsprakenstelsel/10-technische-kern/) van het afsprakenstelsel.

In de technische kern staan de generieke aspecten van de uitgewerkte afspraken en eisen. De solution architectuur is zoveel mogelijk onderverdeeld in herbruikbare bouwblokken. Dit om flexibiliteit te behouden bij het steeds verder groeien van het Twiin Afsprakenstelsel en om de complexiteit zoveel mogelijk te reduceren.

Het hergebruik wordt ook op een andere wijze ingevuld: er wordt verwezen naar standaarden en normen wanneer dat mogelijk is.

### Implementatiewijzer: specifiek

In de implementatiewijzer van de zorgtoepassingen staan de specifieke afspraken en eisen die horen bij een bepaalde zorgtoepassing. Vanuit de zorgtoepassingen worden generieke elementen in de technische kern hergebruikt (hier wordt naar verwezen). Het geheel voor de zorgtoepassingen van Twiin bestaat dan uit actoren en communicatiepatronen die uitgewerkt zijn in transactieschema's en PvE's.

## Samenwerking

De technische kern bevat de generieke solution architectuur waarin technische afspraken zijn opgenomen. Deze technische afspraken worden geschreven in werkgroepen waarin diverse betrokken partijen samenwerken.

De verschillende rollen hebben in de governance van het Twiin Afsprakenstelsel een plek gekregen: voor alle verantwoordelijkheden en afspraken zie: [6 \| Governance](/afsprakenstelsel/6-governance/) en [8 \| Diensten](/afsprakenstelsel/8-diensten/) en [9 \| Voorwaarden](/afsprakenstelsel/9-voorwaarden/) .

## Release Twiin Afsprakenstelsel

Een release van het Twiin Afsprakenstelsel bestaat uit de afspraken waaraan partijen zich committeren en die ook daadwerkelijk geïmplementeerd kunnen worden. Bij het uitbrengen van releases stemt Twiin af met de aangesloten partijen.

### Ondersteuning

Het is niet altijd mogelijk om (direct of op korte termijn) te voldoen aan de gemeenschappelijke afspraken om uit te wisselen. Verschillen moeten dan overbrugd worden. Het Twiin Afsprakenstelsel biedt een aantal 'brugfuncties':

* Twiin heeft een groeimodelgemaakt dat de Twiin Deelnemers helpt om te gaan voldoen aan het Twiin Afsprakenstelsel en te komen tot validatie.

* De deelnemersovereenkomst met samenwerkingsvoorwaarden: Zolang de Twiin Deelnemer nog niet is gevalideerd, kan de Twiin Deelnemer enkel in beperkt verband op basis van de samenwerkingsvoorwaarden de zorgtoepassingen van Twiin uitwisselen ([samenwerkingsvoorwaarden](/afsprakenstelsel/begrip-samenwerkingsvoorwaarden/) zoals omschreven in artikel 3 van de [deelnemersovereenkomst](/afsprakenstelsel/6-1-deelnemersovereenkomst/)).

* Twiin Dienstverlener: om zorgaanbieders te ondersteunen bij het voldoen aan het Twiin Afsprakenstelsel en samenwerkingsvoorwaarden te beheren.

### Ontwikkelsupplement

Het Twiin Afsprakenstelsel bevat afspraken die daadwerkelijk geïmplementeerd kunnen worden. Om ook ruimte te geven aan toekomstige ontwikkelingen en alvast afspraken uit te werken die in de toekomst liggen - en deze ook te publiceren - heeft Twiin het [ontwikkelsupplement](https://ontwikkelsupplement.twiin.nl/) gerealiseerd. Dit ontwikkelsupplement volgt zoveel mogelijk de indeling van het Twiin Afsprakenstelsel maar kan - in verschillende niveaus van volwassenheid - incompleet uitgewerkte onderdelen bevatten. Het ontwikkelsupplement kent geen vaststaand releasebeleid.
