---
title: "7.3 | Toepasselijke normen"
slug_ta: "7-3-toepasselijke-normen"
weight: 77
parent: "7-juridische-context"
ancestors: ["7-juridische-context"]
prev: "7-2-toelichting-verwerkingsverantwoordelijkheid"
next: "7-4-informatiebeveiligingsbeleid"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/7-3-toepasselijke-normen.md"
stelselversie: "2.0.0"
---
In dit hoofdstuk staat een overzicht van de NEN-normen die van toepassing zijn op het beschikbaar stellen en uitwisselen van gezondheidsgegevens. Per onderdeel is een samenvatting opgenomen van de inhoud. Tevens is aangeduid per norm op welke manier het Twiin Afsprakenstelsel invulling geeft aan de norm.

## **Normenkader informatiebeveiliging**

Om veilig met elektronische medische gegevens om te gaan, heeft het Nederlands Normalisatie-instituut (NEN) een aantal normen ontwikkeld. De eerste norm die is ontwikkeld is de NEN 7510, de norm voor informatiebeveiliging in de zorg. Deze norm is gebaseerd op de Code voor Informatiebeveiliging, de ISO-27000-serie. De reden om deze NEN-norm op te stellen is dat er zorgspecifieke aandachtspunten zijn, met name het belang van de vertrouwelijkheid en integriteit van persoonlijke gezondheidsinformatie. De NEN 7510 is voor de zorg aangevuld met NEN 7512 vertrouwensbasis voor gegevensuitwisseling en de NEN 7513 logging. Zorgaanbieders zijn verplicht om NEN 7510 toe te passen bij de verwerking van BSN en alle drie de normen bij gebruik van een elektronisch uitwisselingssysteem.

### **NEN 7510: Informatiebeveiliging in de zorg (NEN 7510-1:2024 en NEN 7510-2:2024+A1:2026)**

De NEN 7510 bestaat uit twee onderdelen. NEN 7510-1 beschrijft de eisen voor het vaststellen, implementeren, bijhouden en continu verbeteren van een managementsysteem voor informatiebeveiliging.

NEN 7510-2 voorziet in richtlijnen voor zorginstellingen en andere beheerders van persoonlijke gezondheidsinformatie over hoe het beste de beschikbaarheid, integriteit en vertrouwelijkheid van dergelijke informatie kan beschermen.

#### **NEN 7512: Vertrouwensbasis voor gegevensuitwisseling (NEN 7512:2022)**

In de NEN 7512 is een methodiek uitgewerkt voor het classificeren van risico's en het vaststellen van beheersmaatregelen bij de uitwisseling van gegevens. Deze norm bepaalt dat authenticatie van gebruikers van uit te wisselen persoonlijke gezondheidsinformatie in overeenstemming met eIDAS moet zijn, waarbij het betrouwbaarheidsniveau 'hoog' moet worden gebruikt.

De norm verplicht ook ondertekening van het uitgewisselde met een elektronische handtekening op het juiste eIDAS betrouwbaarheidsniveau. In de norm staat hierover het volgende: "Ondertekening bij uitwisseling dient twee doelen. Ten eerste de toegenomen zekerheid omtrent de integriteit van de uitgewisselde gegevens en ten tweede de zekerheid omtrent de afzender. Immers, veel instellingen hebben grote hoeveelheden medewerkers en voorkomen behoort te worden dat een niet daartoe geautoriseerde medewerker de indruk kan wekken dat een onjuiste uitwisseling eigenlijk een goede uitwisseling is."

##### **NEN 7513: Logging (NEN 7513:2024)**

Deze norm bepaalt:

* welke gegevens in de logging aanwezig moeten zijn

* welke gebeurtenissen moeten worden gelogd

* welke gegevens van die gebeurtenissen moeten worden vastgelegd

* aan welke kwaliteitseisen het loggen en de logbestanden moeten voldoen

Verder biedt de norm houvast aan zorginstellingen en andere beheerders van persoonlijke gezondheidsinformatie over het verstrekken van informatie over wie toegang heeft gehad tot haar of zijn elektronisch cliëntdossier.

*Toepassing op het Twiin Afsprakenstelsel*

De [Voorwaarden Twiin Deelnemer](/afsprakenstelsel/9-1-validatievoorwaarden-twiin-deelnemer/) verplichten de Twiin Deelnemer aantoonbaar te zorgen voor een veilig en zorgvuldig gebruik van het eigen zorginformatiesysteem en een veilig en zorgvuldig gebruik van het uitwisselingssysteem, overeenkomstig het bepaalde in NEN 7510, NEN 7512 en NEN 7513. De normen zijn toegepast in het [vertrouwensmodel](/afsprakenstelsel/5-vertrouwensmodel/) en dan met name in de onderdelen [authenticatie](/afsprakenstelsel/5-2-vertrouwen-authenticatie/), [autorisatie](/afsprakenstelsel/5-3-vertrouwen-autorisatie/) en [logging](/afsprakenstelsel/5-6-vertrouwen-logging/) en ook in de uitwerking van die functies in de [technische kern](/afsprakenstelsel/10-technische-kern/).

## **Generieke functies**

### NEN 7517: Toestemming (NEN 7517:2026)

Deze norm beschrijft de eisen aan processen en systemen die een rol spelen bij de uitwisseling van medische gegevens onder veronderstelde toestemming, uitdrukkelijke toestemming en situaties waarvoor geen toestemming nodig is zoals waarneming en vervanging.

*Toepassing op het Twiin Afsprakenstelsel*

Het Twiin Afsprakenstelsel is in lijn met het kader wat de norm stelt.

#### NEN 7518: Identificatie en authenticatie

Deze NEN-norm voor identificatie en authenticatie (NEN 7518) is nog in ontwikkeling. De publieke consultatie is afgerond en de werkgroep verwerkt nog de ontvangen commentaren.

*Toepassing op het Twiin Afsprakenstelsel*

Twiin volgt de ontwikkeling en als de norm is vastgesteld, zullen de relevante onderdelen van het vertrouwensmodel zo nodig worden aangepast.

##### NEN7519: Lokalisatie (NEN 7519:2026)

NEN 7519 bevat de eisen aan het vastleggen en het uitwisselen van lokalisatiegegevens, die beschrijven waar bepaalde lokaliseerbare datasets (LDS'en; zie 3.10) opvraagbaar zijn.

*Toepassing op het Twiin Afsprakenstelsel*

Het ministerie van VWS ontwikkelt de Nationale Verwijsindex (NVI) om de generieke functie 'Lokaliseren' te vervullen. Zo lang deze er niet is, verwijst Twiin voor zorgtoepassing Beeldbeschikbaarheid naar Mitz.

##### NEN 7520: Autorisatie

De norm voor autorisatie is nog in ontwikkeling. Deze norm gaat bij gegevensuitwisseling over welke gegevens mogen worden verstrekt, opgevraagd en ingezien en door wie. De norm zal bestaan uit twee delen. Deel 1 stelt eisen aan het opstellen en het beheren van de afspraken over autorisatie en deel 2 zal eisen bevatten die aan de techniek en het inrichten van een autorisatieafspraak worden gesteld.

De NEN 7520-1 specificeert eisen aan het opstellen en het beheren van een autorisatieafspraak. Hierbij gaat het om: 1) eisen aan de inhoud en structuur van een autorisatieafspraak (kwaliteit en beheer); 2) eisen aan de rollen bij het opstellen en beheren van een autorisatieafspraak (governance); 3) eisen aan het proces voor het opstellen en beheren van een autorisatieafspraak (processtappen).

*Toepassing op het Twiin Afsprakenstelsel*

Twiin volgt de ontwikkeling van norm. Na publicatie van de definitieve NEN 7520-1 bekijkt Twiin of het proces dat in die norm is beschreven voor iedere zorgtoepassing gevolgd kan worden.

## **Specifieke gegevensuitwisselingen**

### NEN 7503: Voorschrijven en ter handstellen medicatie (NEN 7503:2022)

NEN 7503 specificeert de use cases voor het voorschrijven en het ter hand stellen van medicatie en de daarvoor benodigde verwerking en uitwisseling van medicatiegegevens. NEN 7503 formuleert eisen voor zorgaanbieders om hiervoor de gecertificeerde informatiesystemen zorgvuldig in te zetten en te beheren. NEN 7503 specificeert daarnaast de eisen waaraan informatiesystemen en de elektronische berichtuitwisseling tussen voorschrijvers van medicatievoorschriften en verstrekkers van geneesmiddelen moeten voldoen.

*Toepassing op het Twiin Afsprakenstelsel*

Twiin wil in de toekomst ook voor deze gegevensuitwisselingen een implementatiewijzer opstellen.

#### NEN 7540: Basisgegevensset Zorg (NEN 7540:2024)

NEN 7540 specificeert twee use cases voor de uitwisseling van de BgZ tussen instellingen voor medisch specialistische zorg. De twee use cases zijn: uitwisseling BgZ bij verwijzing of overdracht en opvraging BgZ bij eerdere behandelaar. NEN 7540 formuleert eisen voor zorgaanbieders om hiervoor de gecertificeerde zorginformatiesystemen en elektronische uitwisselingssystemen zorgvuldig in te zetten en te beheren.

*Toepassing op het Twiin Afsprakenstelsel*

Twiin heeft een implementatiewijzer opgesteld voor de [Basisgegevensset Zorg](/afsprakenstelsel/z1-bgz-implementatiewijzer-basisgegevensset-zorg/).

##### NEN 7541: Beeldbeschikbaarheid

De norm voor beeldbeschikbaarheid is nog in ontwikkeling. Twiin volgt de ontwikkeling van de NEN-normering en zal de [implementatiewijzer Beeldbeschikbaarheid](/afsprakenstelsel/z2-bb-implementatiewijzer-beeldbeschikbaarheid/) aanpassen waar nodig om in lijn te blijven met deze norm. Ook draagt de Twiin Organisatie bij aan de ontwikkeling van deze norm met kennis en expertise.

*Toepassing op het Twiin Afsprakenstelsel*

Twiin ontwikkeld een implementatiewijzer voor [Beeldbeschikbaarheid](/afsprakenstelsel/z2-bb-implementatiewijzer-beeldbeschikbaarheid/).

##### NEN 7542: Medicatiegegevens, NEN 7545: eOverdracht, NEN 7546: Acute zorg

NEN 7542 en NEN 7545 zijn gepubliceerd. NEN 7546 is in ontwikkeling

*Toepassing op het Twiin Afsprakenstelsel*

Twiin wil in de toekomst ook voor deze gegevensuitwisselingen een implementatiewijzer opstellen.
