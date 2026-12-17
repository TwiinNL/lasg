---
title: "8.2.2 | Validatie GTK"
slug_ta: "8-2-2-validatie-gtk"
weight: 87
parent: "8-2-valideren"
ancestors: ["8-diensten", "8-2-valideren"]
prev: "8-2-1-validatie-twiin-deelnemer"
next: "8-3-ketenregie"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/8-2-2-validatie-gtk.md"
stelselversie: "2.0.0"
---
## Omschrijving van de dienst

Wanneer een [GTK Leverancier](/afsprakenstelsel/begrip-gtk-leverancier/) kenbaar maakt gereed te zijn voor uitwisseling van een zorgtoepassing start de validatie. De dienst validatie heeft als doel de GTK Leverancier te begeleiden bij het validatieproces.

Een leverancier van een [GTK](/afsprakenstelsel/begrip-gtk/) dient deze per zorgtoepassing te laten valideren door Twiin.

## Doelstelling

De doelstelling van de dienst Validatie GTK is om op een zorgvuldige en beheerste wijze te gebruiken applicaties binnen Twiin te valideren. GTK Leveranciers moeten zorgen dat hun GTK voldoet aan de [Validatievoorwaarden GTK](/afsprakenstelsel/9-3-validatievoorwaarden-gtk/) om dit vertrouwen te kunnen waarborgen.

## Toegevoegde waarde

Met een validatie toont een GTK Leverancier aan zijn klanten aan dat zijn applicatie voldoet aan de eisen die het Twiin Afsprakenstelsel stelt aan het GTK voor de betreffende zorgtoepassing. Twiin begeleidt het proces validatie van het GTK en controleert of deze aan alle eisen voldoet. Doordat Twiin alle validatieprocessen begeleidt, profiteren GTK Leveranciers direct van deze kennis en ervaring. Doordat alle GTK's op dezelfde wijze worden getoetst, kunnen klanten van de GTK Leverancier erop vertrouwen dat het GTK aan alle eisen voldoet. Twiin kan eventuele generieke problemen in het proces validatie snel herkennen en daarvoor oplossingen zoeken.

De dienst Validatie GTK beschrijft de stappen om applicaties te valideren zodat deze binnen Twiin als GTK gebruikt kunnen worden.

## Verantwoordelijkheden

Diverse partijen hebben verantwoordelijkheden en taken in het proces Validatie GTK:

* De GTK Leverancier is verantwoordelijk voor het implementeren van de voorwaarden die het Twiin Afsprakenstelsel stelt. Hij stelt de benodigde documentatie en bewijsstukken beschikbaar voor de toetsing.

* Een [Twiin Casemanager](/afsprakenstelsel/begrip-twiin-casemanager/) voert de volgende taken uit bij het proces Validatie GTK:

  * Houdt het intakegesprek en geeft informatie over de procedure en vereisten.

  * Administreert het validatiedossier en controleert op de volledigheid ervan.

  * Controleert of voldaan wordt aan de voorwaarden.

  * Stelt het advies op.

* Het Twiin Bestuur beoordeelt de validatie o.b.v. het advies van de Twiin Casemanager en geeft een Bewijs van Validatie GTK uit.

## Hervalideren

Het Bewijs van Validatie GTK is enkel van toepassing op de gevalideerde versie van het GTK.

Het opnieuw doorlopen van de dienst Validatie vindt plaats:

* Tijdig voor het verlopen van de geldigheid van de validatie. De geldigheidsduur wordt meegegeven in het Bewijs van Validatie GTK.

* Bij grote wijzigingen in de voorwaarden.

* Bij nieuwe versies (major release) van het GTK zelf.

* Als dat vereist is door de Twiin Organisatie op basis van de dienst [handhaving](/afsprakenstelsel/8-5-handhaving/).

## Toelichting proces Valideren GTK

| 1. Aanmelden | |
|---|---|
| Input | Besluit van een leverancier dat zijn GTK gereed is voor validatie van een zorgtoepassing |
| Activiteit | Een huidige of nieuwe GTK Leverancier meldt zich bij Twiin met een verzoek tot (uitbreiding) validatie. |
| Output | Informatie over de nieuwe leverancier, GTK en zorgtoepassing |
| Wie? | * GTK Leverancier |

| 2. Intake | |
|---|---|
| Input | Intake van een nieuwe GTK of nieuwe zorgtoepassing |
| Activiteit | Twiin houdt een intake en informeert de verzoekende partij over procedure en voorwaarden. Hierbij zal ook kenbaar gemaakt worden waar een leverancier gedurende het proces met zijn vragen terecht kan. |
| Output | * Samenvatting van intake en plan voor vervolg |
| Wie? | * Twiin Casemanager * GTK Leverancier |

| 3. Testen door leverancier | |
|---|---|
| Input | GTK inclusief testscript en testomgeving van Twiin |
| Activiteit | * Leverancier ontvangt een account voor de Twiin-validatieomgeving van de zorgtoepassing. * Leverancier koppelt zijn GTK aan de Twiin-validatieomgeving van de zorgtoepassing. * Leverancier doorloopt de testscenario's van de desbetreffende zorgtoepassing. * Leverancier voegt de documentatie toe behorend bij de generieke voorwaarden indien het een nieuw GTK betreft De volgende testfases worden doorlopen: * Testen van de inhoud van berichten * Testen van de gehele keten op de validatieomgeving, zoals beschreven in de implementatiehandleiding van de desbetreffende zorgtoepassing, |
| Output | * Beide testfases zijn met succes doorlopen en het beoordelen van de output kan starten. |
| Wie? | * Twiin Casemanager * GTK Leverancier |

| 4. Validatie | |
|---|---|
| Input | Testresultaten en aangeleverde documentatie |
| Activiteit | Gedurende de validatie zullen de resultaten uit de testfase gecontroleerd worden. Als alle testen die benodigd zijn voor validatie goed zijn afgerond kan het advies worden afgegeven om de applicatie het predicaat 'Twiin Gevalideerd' te geven. |
| Output | Beoordeling van de testresultaten en aangeleverde documentatie met een advies |
| Wie? | * Twiin Casemanager * Twiin Organisatie * GTK Leverancier |

| 5. Beoordeling advies | |
|---|---|
| Input | Advies naar aanleiding van de beoordeling van de testresultaten en aangeleverde documentatie |
| Activiteit | Bestuur van Twiin beoordeelt de testresultaten en aangeleverde documentatie o.b.v. het advies van de Twiin Casemanager. |
| Output | Besluit, positief of negatief, over Validatie GTK door Twiin, inclusief een periode dat de validatie van kracht blijft en een hervalidatie benodigd is. |
| Wie? | * Twiin Bestuur |

| 6. Definitief maken validatie | |
|---|---|
| Input | Positief besluit Validatie GTK door Twiin Bestuur |
| Activiteit | Leverancier GTK ontvangt een Bewijs van Validatie GTK |
| Output | Bewijs van Validatie GTK voor één of meer zorgtoepassingen |
| Wie? | * Twiin Bestuur * GTK Leverancier |
