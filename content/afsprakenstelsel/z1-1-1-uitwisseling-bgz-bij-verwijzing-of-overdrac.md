---
title: "Z1.1.1 | Uitwisseling BgZ bij verwijzing of overdracht"
slug_ta: "z1-1-1-uitwisseling-bgz-bij-verwijzing-of-overdrac"
weight: 187
parent: "z1-1-bgz-volume-0-functioneel-overzicht"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-1-bgz-volume-0-functioneel-overzicht"]
prev: "z1-1-bgz-volume-0-functioneel-overzicht"
next: "z1-1-2-opvraging-bgz-bij-eerdere-behandelaar"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-1-1-uitwisseling-bgz-bij-verwijzing-of-overdrac.md"
stelselversie: "2.0.0"
---
Deze pagina beschrijft de uitwisseling in het geval van het versturen van de BgZ bij een verwijzing of overdracht. De [Z1.2.1 \| TTA Exchanging BgZ - FHIR Notified Pull](/afsprakenstelsel/z1-2-1-tta-exchanging-bgz-fhir-notified-pull/) beschrijft de technische invulling van deze uitwisseling binnen Twiin.

> [!INFO]
> Proudly copied from Nictiz: <https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1_BgZ_MSZ_Informatiestandaard#Use_case_1:_Uitwisseling_BgZ_bij_verwijzing_of_overdracht>

## Doel en relevantie

Bij het verzenden van een BgZ naar een andere instelling kan van verschillende varianten sprake zijn.

* Een arts verwijst naar een andere arts, of er is een overdracht van een patiënt naar die andere instelling (en afdeling daarbinnen) en de eigen behandeling is daarmee afgelopen.

* Een tweede arts doet een deel van de behandeling zonder dat de eerdere arts de (eigen) behandeling beëindigt.

In al deze gevallen spreken we in deze informatiestandaard van verwijzing en/of overdracht. We maken geen strikt onderscheid tussen verwijzen en overdracht, en ook niet op de vraag of de verwijzende arts al dan niet bij de behandeling betrokken blijft. Dat kan per zorgproces nader bepaald worden. De essentie hier is dat de tweede arts een eigen, zelfstandige behandelovereenkomst met de patiënt aangaat.
![image-20231004-092303.png](/images/ta200/68aaeac1-image-20231004-092303.png)

## Bedrijfsrollen

| Rol | Toelichting |
|---|---|
| Verwijzer | De arts die een patiënt verwijst of overdraagt naar een andere arts bij een andere instelling en in het kader daarvan de BgZ deelt. |
| Nieuwe behandelaar | De arts van de andere instelling die de BgZ ontvangt en een behandelovereenkomst met de patiënt aangaat (of voortzet). |

## Proces en context

### Patient journey

Een patiënt is onder behandeling bij een oncoloog in een regionaal ziekenhuis. De patiënt heeft een complexe aandoening, waarvoor de behandeling beter voortgezet kan worden in een nabij academisch ziekenhuis. De behandelend arts verwijst de patiënt door naar het academisch ziekenhuis, en verstrekt daarbij (alle of een deel van) de volgende documenten:

1. een verwijsbrief;

2. de BgZ van de patiënt;

3. eventuele verdere bijlagen of verwijzingen.

De patiënt komt op een consult in het academisch ziekenhuis. De behandelend arts daar opent het eigen EPD en ziet de BgZ en de overige informatie uit het regionale ziekenhuis in. Het academisch ziekenhuis zet de behandeling voort.

### Precondities

* De patiënt is onder behandeling in een instelling.

* De behandelend arts is geautoriseerd om de BgZ te mogen versturen

* De behandelend arts besluit tot verwijzing of overdracht.

* De gegevens van de patiënt zijn vastgelegd in het EPD.

* Behandelend en ontvangend ziekenhuis kunnen digitaal de BgZ uitwisselen.

### Trigger event

Het besluit van een arts om een patiënt te verwijzen of over te dragen aan een andere instelling, waar de patiënt onder behandeling zal komen.

### Proces

1. De behandelend arts kiest een instelling en specialisme (en mogelijk een zorgverlener binnen die instelling) waarnaar verwezen wordt.

2. De behandelend arts rondt de verwijzing af.

3. De BgZ wordt verzonden.

   * De stap: "verzenden BgZ" kan expliciet zijn, maar kan ook "onder water" geschieden, bijvoorbeeld als deel van het afronden van de verwijzing.

4. Een arts in de ontvangende instelling ziet de BgZ in, en neemt (indien gewenst) alle of een deel van de gegevens over. Denk eraan dat opvragen binnen dient te gebeuren binnen de geldigheidsduur waarbinnen gegevensuitwisseling in het kader van de verwijzing mag plaatsvinden. De geldigheidsduur van een verwijzing dan wel overdracht binnen de tweede lijn is gebaseerd op de geldigheidsduur die gehanteerd wordt tussen de eerste en tweedelijns verwijzingen, namelijk **één jaar**. Dit is afgestemd met de koepels FMS, NVZ, NFU en ZKN en wordt tot nader order gehanteerd als veldnorm.

### Annuleren

Het kan zijn dat er redenen zijn waarom de communicatiepartner de BgZ niet meer op hoeft te vragen. Het uitgestuurde verzoek om de BgZ op te vragen kan geannuleerd worden met een [bericht](/afsprakenstelsel/z1-3-2-twiin-02-cancel-bgz-notification-task/), maar het is niet verplicht dit bericht te versturen. Dit annuleringsbericht moet wel ontvangen kunnen worden. Over de verdere inhoudelijke verwerking van het annuleringsbericht doet Twiin nog geen uitspraak.

Tijdens de eerste uitwisseling onder 1.3.x en 1.4 zal onderzocht worden wat het effect kan zijn van het annuleren op het zorgproces en eventueel al geraadpleegde informatie. De details volgen bij tafels bij (opzet van) een kwaliteitsrichtlijn, norm of informatiestandaard.
