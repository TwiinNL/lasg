---
title: "4.2 | Twiin Principes"
slug_ta: "4-2-twiin-principes"
weight: 52
parent: "4-architectuur"
ancestors: ["4-architectuur"]
prev: "4-1-context"
next: "4-3-conceptuele-architectuur"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/4-2-twiin-principes.md"
stelselversie: "2.0.0"
---
De Twiin Principes zijn fundamentele uitgangspunten - afgeleid van de missie, visie, doelstellingen, en architectuurcontext van Twiin. Ze geven richting en structuur aan het ontwerp van het afsprakenstelsel. De principes zijn voorzien van een rationale, waarin de belangrijkste ontwerp-afwegingen zijn opgenomen met bijbehorende implicaties. De rationale beschrijft de reden waarom het principe van belang is. De implicatie geeft aan wat er moet gebeuren om dit principe te realiseren, vaak op organisatorisch vlak.
![2025-1117-Twiin-Principes-Afsprakenstelsel.png](/images/ta200/ee83778a-2025-1117-Twiin-Principes-Afsprakenstelsel.png)

Zoals in hoofdstuk [4.1 \| Context](/afsprakenstelsel/4-1-context/) beschreven, vormt de GISA een belangrijk extern krachtenveld bij het realiseren van de architectuur van Twiin. In deze versie van het afsprakenstelsel wordt daarom al zoveel mogelijk de relatie tussen de Twiin Principes en die van de GISA gelegd. In de volgende versie van het Twiin Afsprakenstelsel vervangen we waar mogelijk Twiin Principes door GISA-principes.

## P1. Landelijke beschikbaarheid en hergebruik van gezondheidsgegevens

| | |
|---|---|
| **P1** | **Landelijke beschikbaarheid en hergebruik van gezondheidsgegevens** |
| Statement | Landelijke en zorgbrede (domeinoverstijgende) beschikbaarheid van gegevens door zorginfrastructuren te verbinden met afspraken op alle lagen van het interoperabiliteitsmodel. Het doel is deze gegevens in te zetten voor preventie, zorg en welzijn en secundair gebruik. In eerste instantie zal de focus van Twiin vooral nog gericht zijn op beschikbaarheid en hergebruik binnen de zorg. |
| Rationale | |
| Zorg vindt steeds meer plaats in meerdere instellingen vaak over de regio's heen. Personen zijn mobiel en hebben onafhankelijk van waar ze zich bevinden binnen Nederland recht op de juiste zorg. Momenteel is de reikwijdte van de zorg vaak nog beperkt tot regionaal, lokaal of categoraal niveau. **Draagt bij aan de Twiin-doelstelling(en):** * [x] Invulling geven aan kaders en regie * [x] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [x] Verbinden en ondersteunen * [ ] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [ ] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P1.1 | Afstemming op alle lagen: politiek, bestuurlijk, bij (beroeps-)verenigingen, op gebied van informatiestandaarden en infrastructuren op landelijk niveau en in samenwerking met regionale en lokale organisaties. |
| P1.2 | Twiin is schaalbaar en bruikbaar voor landelijke uitwisseling. |
| P1.3 | Uitwisseling via knooppunten, gebruikmakend van (bestaande) gemeenschappelijke voorzieningen. |
| P1.4 | Uit te breiden naar meerdere zorgtoepassingen. De architectuur van Twiin moet flexibel genoeg zijn om toekomstige (nieuwe) zorgtoepassingen te ondersteunen. |
| GISA | |
| **Relatie met GIS Architectuurprincipe(s):** * [ ] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [x] 1.2. GIS02- Het GIS is samenhangend en adaptief * [x] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [x] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [ ] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [ ] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [ ] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |

## P2. Twiin is een vertrouwd netwerk van organisaties

| | |
|---|---|
| **P2** | **Twiin is een vertrouwd netwerk van organisaties** |
| Statement | Twiin is een verzameling van autonome actoren die van elkaar afhankelijk zijn om een gemeenschappelijk probleem op te lossen. Door afspraken met elkaar te maken over hoe we elkaar kunnen vertrouwen (het vertrouwensmodel) en deze te borgen door middel van validatie en technische maatregelen ontstaat onderling vertrouwen. |
| Rationale | |
| Om problemen op te lossen die door een enkele organisatie moeizaam of helemaal niet kunnen worden opgelost. **Draagt bij aan de Twiin-doelstelling(en):** * [x] Invulling geven aan kaders en regie * [ ] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [x] Verbinden en ondersteunen * [x] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [ ] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P2.1 | Twiin kent een governancestructuur met rollen, taken, verantwoordelijkheden en bevoegdheden om besluiten te nemen voor ontwikkeling en beheer. |
| P2.2 | Twiin kent een afsprakenstelsel dat bestaat uit een set van samenhangende afspraken, procedures en regels op gebied van organisatie, besturing, toezicht, beheer, architectuur, toepassingen, techniek met als doel het realiseren en borgen van het vertrouwen binnen het Twiin-netwerk. |
| GISA | |
| **Relatie met GIS Architectuurprincipe(s):** * [ ] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [ ] 1.2. GIS02- Het GIS is samenhangend en adaptief * [x] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [ ] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [x] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [x] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [ ] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |

## P3. Het Twiin Afsprakenstelsel leeft en blijft zich ontwikkelen

| | |
|---|---|
| **P3** | **Het Twiin Afsprakenstelsel leeft en blijft zich ontwikkelen** |
| Statement | Het Twiin Afsprakenstelsel is een levend document. We groeien door ervaringen en verwerken deze in het afsprakenstelsel. |
| Rationale | |
| Om doorontwikkeling mogelijk te maken én te kunnen leren van tussentijdse ervaringen, volgt het afsprakenstelsel een groeipad. Om voortgang te laten zien, te gebruiken wat er al is en z.s.m. oplossingen te integreren. Daarbij is ook de haalbaarheid van realisatie, waaronder de aansluiting op de huidige ontwikkelingen in de markt, een criterium. Daar waar duidelijkheid nodig is in de afspraken die pas op termijn van kracht zijn, maar die op enig moment nog niet haalbaar zijn, kan een groeipad worden afgesproken. **Draagt bij aan de Twiin-doelstelling(en):** * [x] Invulling geven aan kaders en regie * [ ] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [ ] Verbinden en ondersteunen * [ ] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [x] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P3.1 | Het doel van Twiin is het faciliteren van meerdere zorgtoepassingen en generieke afspraken voor het landelijk beschikbaar maken en/of uitwisselen van gegevens. |
| P3.2 | Twiin heeft als ambitie om zorgdomeinbreed te faciliteren. |
| P3.3 | De meerjarenagenda van de Wegiz wordt gevolgd, waarbij ook gekeken wordt naar de aanpassingen vanuit LDN, IGF en EHDS. |
| GISA | |
| **Relatie met GIS Architectuurprincipe(s):** * [ ] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [x] 1.2. GIS02- Het GIS is samenhangend en adaptief * [ ] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [ ] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [ ] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [ ] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [x] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |

## P4. De functionele behoeften van zorgverleners, zorgaanbieders en cliënten zijn leidend

| | |
|---|---|
| **P4** | **De functionele behoeften van zorgverleners, zorgaanbieders en cliënten zijn leidend** |
| Statement | De functionele behoeften van zorgverleners, zorgaanbieders en cliënten zijn leidend voor het Twiin Afsprakenstelsel. |
| Rationale | |
| De voornaamste drijfveer van Twiin is om invulling te geven aan de functionele behoeften van zorgverleners en cliënten op zodanige wijze dat landelijke dekking en maximaal hergebruik mogelijk is en daardoor de zorgverlener te ontlasten van registratielast en de zorg te verbeteren. Ook validatie wordt zo ingericht dat de belasting zo beperkt mogelijk is. **Draagt bij aan de Twiin-doelstelling(en):** * [ ] Invulling geven aan kaders en regie * [ ] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [x] Verbinden en ondersteunen * [x] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [ ] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P4.1 | Keuzes die gemaakt worden bij de doorontwikkeling van Twiin worden getoetst aan de functionele behoeften van zorgverleners en zorgaanbieders. |
| GISA | |
| **Relatie met GIS Architectuurprincipe(s):** * [x] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [x] 1.2. GIS02- Het GIS is samenhangend en adaptief * [ ] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [ ] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [ ] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [ ] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [ ] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |

## P5. Deelname aan Twiin is vrijwillig, maar niet vrijblijvend

| | |
|---|---|
| **P5** | **Deelname aan Twiin is vrijwillig, maar niet vrijblijvend** |
| Statement | *Vrijwillig* Een zorgaanbieder besluit zelf om wel of niet aan te sluiten en voor welke zorgtoepassing dit gebeurt. *Niet vrijblijvend* Deelnemende zorgaanbieders dienen te voldoen aan de afspraken van het afsprakenstelsel. |
| Rationale | |
| Zorgaanbieders die aansluiten moeten er op kunnen vertrouwen dat andere aangesloten zorgaanbieders conform het afsprakenstelsel werken. **Draagt bij aan de Twiin-doelstelling(en):** * [x] Invulling geven aan kaders en regie * [ ] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [ ] Verbinden en ondersteunen * [x] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [x] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P5.1 | Op basis van Wegiz kunnen zorgaanbieders verplicht zijn om bepaalde gegevens digitaal uit te wisselen. Zodra de implementatietermijn is verlopen zal de EHDS zorgaanbieders verplichten om - voor de prioritaire categorieën - gegevens digitaal en gestandaardiseerd uit te wisselen. Door aansluiting bij Twiin kan dit vervolgens in de praktijk worden gerealiseerd. |
| P5.2 | Elke deelnemende zorgaanbieder beoogt uitwisseling met alle deelnemers van de infrastructuur binnen de zorgtoepassing waarin wordt deelgenomen. Het afsprakenstelsel verplicht deelnemers niet om daadwerkelijk gegevens uit te wisselen. Dat is uiteindelijk aan de zorgaanbieder/cliënt. |
| P5.3 | Zorgaanbieders die aansluiten hebben een inspanningsverplichting om gegevens beschikbaar te stellen. |
| GISA | |
| **Relatie met GIS Architectuurprincipe(s):** * [ ] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [ ] 1.2. GIS02- Het GIS is samenhangend en adaptief * [ ] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [ ] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [ ] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [ ] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [ ] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |

## P6. Keuzevrijheid voor zorgaanbieders en leveranciers

| | |
|---|---|
| **P6** | **Keuzevrijheid voor zorgaanbieders en leveranciers** |
| Statement | Zowel de 'bewegingsvrijheid' van zorgaanbieders, als de keuzevrijheid van beheerders en leveranciers moet zo veel mogelijk in stand worden gehouden. |
| Rationale | |
| De zorgaanbieder moet de vrijheid hebben in de keuze van leveranciers die het beste bij de bedrijfsprocessen past of economisch gezien het meest voordelig is. Zorgaanbieders moeten eenvoudig kunnen aansluiten, met zo min mogelijk drempels. Leveranciers hebben gelijke kansen om deel te nemen. **Draagt bij aan de Twiin-doelstelling(en):** * [ ] Invulling geven aan kaders en regie * [x] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [x] Verbinden en ondersteunen * [ ] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [ ] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P6.1 | Twiin levert een overzicht van aansluitvoorwaarden voor zorgaanbieders, GTK Beheerders, Twiin Dienstverleners en GTK's. |
| GIS-Architectuur | |
| **Relatie met GIS Architectuurprincipe(s):** * [ ] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [x] 1.2. GIS02- Het GIS is samenhangend en adaptief * [x] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [ ] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [ ] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [ ] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [ ] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |

## P7. Privacy en Security by Design

| | |
|---|---|
| **P7** | **Privacy en Security by Design** |
| Statement | Voor Twiin zijn privacy en informatiebeveiliging randvoorwaardelijk. |
| Rationale | |
| Privacy en security zijn randvoorwaardelijk en worden dan ook vanaf het begin meegenomen in het ontwerp en de ontwikkeling. **Draagt bij aan de Twiin-doelstelling(en):** * [x] Invulling geven aan kaders en regie * [ ] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [ ] Verbinden en ondersteunen * [x] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [ ] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P7.1 | Principes en best practices van Security en Privacy by Design worden gehanteerd zoals vereist door de AVG bij het maken en doorontwikkelen van het Twiin Afsprakenstelsel en architectuur. |
| P7.2 | Informatiebeveiliging en privacy worden vanaf het begin en bij doorontwikkeling meegenomen in het vertrouwensmodel en de technische uitwerking hiervan in de kern. Ze hebben impact op alle onderdelen van het afsprakenstelsel. |
| P7.3 | Iedere Twiin Deelnemer zorgt dat wordt voldaan aan de beveiligingsnormen, waaronder met name NEN 7510, NEN 7512 en NEN 7513. |
| GIS-Architectuur | |
| **Relatie met GIS Architectuurprincipe(s):** * [ ] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [ ] 1.2. GIS02- Het GIS is samenhangend en adaptief * [ ] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [ ] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [x] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [x] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [ ] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |

## P8. Gebruik van internationale standaarden

| | |
|---|---|
| **P8** | **Gebruik van internationale standaarden** |
| Statement | Hantering van internationale standaarden boven Europese standaarden, en Europese standaarden boven nationale standaarden. Om technische interoperabiliteit te realiseren, gaat Twiin zoveel mogelijk uit van open (internationale) standaarden. Twiin maakt gebruik van bestaande en in beheer zijnde standaarden, normen en agreements. |
| Rationale | |
| Door gebruik van open internationale standaarden wordt de afhankelijkheid van een leverancier grotendeels voorkomen. De uitwisselbaarheid en herbruikbaarheid wordt verhoogd. Per zorgtoepassing zijn andere partijen betrokken en worden andere gegevens uitgewisseld, waardoor keuze voor een vaste techniek niet altijd de meest passende is. Open internationale standaarden worden breed gedragen en zullen in samenhang met nieuwe standaarden blijven werken (robuust). Zorg is internationaal en leveranciers van informatietechnologieën zijn internationaal. **Draagt bij aan de Twiin-doelstelling(en):** * [x] Invulling geven aan kaders en regie * [x] Borgen van helderheid, toegankelijkheid en toepasbaarheid * [x] Verbinden en ondersteunen * [ ] Borgen van voorwaarden voor veilige en betrouwbare uitwisseling * [ ] Actieve betrokkenheid en continue doorontwikkeling | |
| Implicaties | |
| P8.1 | De keuze is niet gebaseerd op één enkele techniek. Er wordt gekeken wat de juiste keuze is per 'zorgtoepassing' en naar wat mogelijk is, uitgaande van vorige principes en al in gebruik zijnde standaarden. |
| P8.2 | Standaarden moeten implementeerbaar zijn in de Nederlandse setting door meerdere leveranciers en in lijn zijn met toepasselijke wet- en regelgeving. |
| P8.3 | Indien nodig kan er gebruik gemaakt worden van nationale extensies of kunnen nationale extensies ontwikkeld worden. |
| P8.4 | Twiin verwijst naar andere organisaties als het gaat om standaarden, zoals kwaliteitsstandaarden of informatiestandaarden. Hierdoor ontstaat een afhankelijkheid van deze standaarden. De verantwoordelijkheid voor deze standaarden ligt bij de organisaties die deze standaarden creëren en/ of beheren. Ook een eventuele kwalificatie om te voldoen aan deze standaarden ligt bij deze organisaties. |
| P8.5 | Voor elke zorgtoepassing zal door het veld geanalyseerd worden of de bestaande informatiestandaard landelijk toereikend is of dat er toevoegingen moeten komen. Als er nog geen informatiestandaard is, dan wordt deze ontwikkeld (buiten Twiin) op basis van (inter)nationale standaarden. |
| GIS-Architectuur | |
| **Relatie met GIS Architectuurprincipe(s):** * [ ] 1.1. GIS01- Het GIS is mens- en functioneel gericht * [ ] 1.2. GIS02- Het GIS is samenhangend en adaptief * [x] 1.3. GIS03- Het GIS heeft een open federatieve architectuur * [ ] 1.4. GIS04 -- Gezondheidsdata wordt eenmalig vastgelegd onder verantwoordelijkheid van de bron en onder voorwaarden beschikbaar gesteld voor meervoudig gebruik * [ ] 1.5. GIS05 -- Het GIS borgt onderling vertrouwen * [x] 1.6. GIS06- Het GIS borgt de integriteit en kwaliteit van data * [x] 1.7. GIS07 -- Het GIS gebruikt bestaande passende oplossingen | |
