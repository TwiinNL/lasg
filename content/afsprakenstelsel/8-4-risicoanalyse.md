---
title: "8.4 | Risicoanalyse"
slug_ta: "8-4-risicoanalyse"
weight: 93
parent: "8-diensten"
ancestors: ["8-diensten"]
prev: "pve-ketenregie"
next: "8-5-handhaving"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/8-4-risicoanalyse.md"
stelselversie: "2.0.0"
---
## Beschikbaarheid, integriteit en vertrouwelijkheid

De [Twiin Organisatie](/afsprakenstelsel/begrip-twiin-organisatie/) voert periodiek, in overleg met [Twiin Deelnemers](/afsprakenstelsel/begrip-twiin-deelnemer/), [Twiin Dienstverleners](/afsprakenstelsel/begrip-twiin-dienstverlener/), [GTK Beheerders](/afsprakenstelsel/begrip-gtk-beheerder/) en [GTK Leveranciers](/afsprakenstelsel/begrip-gtk-leverancier/) een risicoanalyse uit gericht op informatieveiligheidsrisico's, zoals vastgelegd in het [informatiebeveiligingsbeleid](/afsprakenstelsel/7-4-informatiebeveiligingsbeleid/). Dit zijn risico's die kunnen leiden tot inbreuken op de beschikbaarheid, integriteit of vertrouwelijkheid van informatie. Hiermee geven partijen invulling aan de plicht in de NEN 7512. Het gaat hier om een risicoanalyse op stelselniveau, dat wil zeggen dat het om de risico's gaat in de onderlinge relatie tussen de betrokken partijen en niet de specifieke analyse bij een betrokken partij. Daarmee zijn alle onderdelen uit het Twiin Afsprakenstelsel onderwerp van de risicoanalyse. Maatregelen die voortkomen uit de analyse kunnen betrekking hebben op de Twiin Deelnemers en hun hele toeleveringsketen, GTK Beheerders, GTK Leveranciers en de Twiin Organisatie.

## Uitgangspunten bij de risicoanalyse

1. De scope van de risicoanalyse wordt bepaald door de architectuur, met name de principes. Op basis hiervan worden uitspraken gedaan over beschikbaarheid, vertrouwelijkheid en integriteit van de informatie binnen scope van het afsprakenstelsel.

2. De risicoanalyse wordt uitgevoerd op basis van de, op het moment van uitvoering, laatst gepubliceerde release van het Twiin Afsprakenstelsel.

3. In de analyse is een vertegenwoordiging van de Twiin Deelnemers, Twiin Dienstverleners, GTK Beheerders en GTK Leveranciers betrokken.

4. Voldoen aan geldende wet- en regelgeving is een startpunt voor alle partijen en een vereiste in de definitie van maatregelen.

5. Het bestuur van de Twiin Organisatie streeft naar een voor de Twiin Deelnemers, GTK Beheerders en GTK Leveranciers aanvaardbaar risiconiveau aan de hand van de impact op de volgende onderwerpen: gezondheid, privacy, financiën, imago en vertrouwen. De Twiin Organisatie bepaalt met betrokkenen wat dit aanvaardbare risiconiveau is. De Twiin Organisatie stelt de risicoanalyse, de risicotolerantie en beveiligingsmaatregelen vast en laat dit proces toetsen in de Privacy- en Securityraad van Twiin.

## Processtappen

Iedere risicoanalyse volgt dezelfde systematiek zoals in NEN 7512 is beschreven:

1. Afstemmen scope en uitgangspunten:

Hieronder valt het bepalen van de toepasselijke kaders, het type data, betrokken partijen, communicatiepatronen en de locatie van de data.

2. Bepaling risicobereidheid (risk appetite)

De risico's worden ingeschat aan de hand van de risicoklassentabel uit de NEN 7512 (A t/m E). Het netto risico moet uiteindelijk binnen de risicobereidheid vallen én binnen een toegestane risicotolerantie die vooraf wordt bepaald.

3. Inventariseren dreigingsbeeld en bedreigingen

Aan de hand van publieke bronnen en eventuele individuele analyses van Twiin Deelnemers wordt een dreigingsbeeld gevormd die van toepassing is op het stelsel. Dit beeld bestaat uit zowel de dreigingen als haar actoren.

4. Vaststellen van gebeurtenissen

Met behulp van de dreigingen worden de gebeurtenissen geïdentificeerd die tot een risico kunnen leiden.

5. Kwantificeren van de bruto risico's

De gevolgklasse en kans zonder mitigerende maatregelen leiden tot het bruto risico. Hierbij is de gevolgklasse gedifferentieerd in de impact voor een patiënt, betrokkene, organisatie en maatschappij. De bruto- en later ook de netto risico's worden ingeschat met behulp van de klassentabellen uit de norm.

6. Bepalen maatregelen (risicobehandeling)

Na de bepaling van de bruto risico's voor de gebeurtenissen, worden deze zoveel mogelijk gekoppeld aan de "Techniques" uit het MITRE ATT\&CK framework versie 18 (zie: <https://attack.mitre.org/versions/v18/matrices/enterprise/> ). Bij deze techniques horen aanbevolen maatregelen, terug te vinden onder 'Techniques Addressed by Mitigation'.

7. Bepalen restrisico (netto risico)

Het netto risico volgt uit de inschatting wanneer alle maatregelen zijn toegepast. Deze moet lager of gelijk zijn aan de risicobereidheid uit stap 2.

## Maatregelen

De geformuleerde maatregelen kunnen op verschillende manieren worden opgenomen in het afsprakenstelsel. Er kunnen technische specificaties worden geformuleerd voor deelnemers in de technische kern. Beleid en operationele processen kunnen worden vormgegeven, dan wel de voorwaarden worden aangevuld. In een aantal gevallen is de maatregel gekoppeld aan een norm uit de NEN 7510-1 waarbij een Verklaring van Toepasselijkheid kan aantonen dat de maatregel is geïmplementeerd. Bij de overige maatregelen zal een technische validatie of een zelfverklaring worden gevraagd via het proces [validatie](/afsprakenstelsel/8-2-valideren/).

Per maatregel is aangegeven welke rol (Twiin Deelnemers, GTK Leveranciers en de Twiin Organisatie) primair verantwoordelijk is voor de implementatie.

## Verwerking in het afsprakenstelsel

Aantoonbaar voldoen aan de NEN 7510 is wettelijk verplicht bij de gegevensuitwisseling tussen zorgaanbieders. Het Twiin Afsprakenstelsel verplicht de GTK Leverancier, GTK Beheerder en Twiin Deelnemer dan ook aan te tonen dat wordt voldaan aan NEN 7510.

Een NEN 7510-certificering in samenhang met het proces [aansluiten](/afsprakenstelsel/8-1-aansluiten/), het proces [valideren](/afsprakenstelsel/8-2-valideren/), het proces [incidentmelding](/afsprakenstelsel/8-3-1-incidentmelding/) en de dienst [handhaving](/afsprakenstelsel/8-5-handhaving/) dekt de belangrijkste informatiebeveiligingsrisico's van het stelsel af.

Op een aantal onderwerpen zijn maatregelen uit de NEN 7512-norm meer specifiek ingevuld voor uitwisseling op basis van het Twiin Afsprakenstelsel. Deze maatregelen staan in het [Normenkader informatiebeveiliging](/afsprakenstelsel/7-3-toepasselijke-normen/). Deze maatregelen zijn vastgelegd in de [validatievoorwaarden Twiin Deelnemer](/afsprakenstelsel/9-1-validatievoorwaarden-twiin-deelnemer/) en [Validatievoorwaarden GTK](/afsprakenstelsel/9-3-validatievoorwaarden-gtk/) met nadere invulling in de PvE's zoals het [PvE Netwerkbeveiliging](/afsprakenstelsel/pve-netwerkbeveiliging/). Toetsing van de uitvoering van deze maatregelen vindt plaats via het proces Validatie. Het volgen van de NEN 7510, NEN 7512 en NEN 7513 is - voor Twiin Deelnemers op wie deze wet van toepassing is - ook vereist op basis van de zorgplicht zoals vastgelegd in de Cbw.

## Herijking risicoanalyse

De risicoanalyse is een dienst die in ieder geval jaarlijks en bij bepaalde wijzingen moet worden uitgevoerd. Herijking van de risicoanalyse is nodig op het moment dat:

* wijzigingen in het afsprakenstelsel van invloed kunnen zijn op de risicoanalyse

* er incidenten met aanzienlijke impact zijn

* er bekende wijzigingen zijn in het dreigingslandschap

* er significante technische wijzigingen zijn in de werking van het stelsel

* er wijziging is van wetgeving waar het Twiin Afsprakenstelsel aan moet voldoen

* één van de uitgangspunten wordt gewijzigd
