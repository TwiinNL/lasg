---
title: "Z1.4.4 | BgZ: Autorisatie"
slug_ta: "z1-4-4-bgz-autorisatie"
weight: 194
parent: "z1-4-bgz-volume-3-content"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-4-bgz-volume-3-content"]
prev: "z1-4-3-bgz-fhir-examples"
next: "z1-5-bgz-eisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-4-4-bgz-autorisatie.md"
stelselversie: "2.0.0"
---
Voor de uitwisseling van de BgZ is door de zorgkoepels (voor het AORTA-domein) een [autorisatierichtlijn](https://www.aorta-lsp.nl/over-aorta-lsp/autorisatierichtlijnen/autorisatierichtlijn-basisgegevensset-zorg-bgz)opgesteld. Aan de hand van deze autorisatierichtlijn wordt bepaald welk type zorgverleners de BgZ kunnen verzenden en opvragen en welke niet.

Deze autorisatie-afspraken gaan over de samenwerking tussen zorgprofessionals werkzaam voor:

* Ziekenhuizen

* Universitair medische centra

* Zelfstandige klinieken

Het gaat om gegevens uit het patiëntendossier van de zorgaanbieder die de gegevens beheert of onder zich heeft (brondossierhouder). Daarnaast worden afspraken vastgelegd over het beschikbaar stellen van niet-gestructureerde documenten, die logischerwijs bij onderhavige uitwisseling van de BgZ horen. Denk hierbij aan verslagen van eerder uitgevoerd onderzoek, een verwijsbrief of een verzoek om expertise. Het betreft dan de situatie waarin de patiënt wordt verwezen of overgedragen. Hiervoor geldt dezelfde autorisatie.

Op AORTA-specifieke afspraken na, ziet Twiin geen reden om af te wijken van de autorisatierichtlijn die de betrokken zorgkoepels hebben afgesproken. Onderstaande tabel is een samenvoeging van de autorisatiematrix uit paragraaf 3.5.3 van de autorisatierichtlijn met de arts-specialisaties (rolcode 01.\*) uit tabel uit paragraaf 3.4 van hetzelfde document. Dit betekent concreet dat alleen de volgende rollen de BgZ mogen versturen en/of raadplegen. Bij het opvragen van de BgZ kunnen niet-gestructureerde documenten worden meegezonden, waarvoor dezelfde autorisaties gelden. Een zorgaanbieder zal, mochten UZI-rolcodes niet gebruikt worden, de lokale functies en rollen moeten plotten op deze UZI-rolcodes en daarmee de autorisatie op het verwerken van de BgZ moeten bepalen.

| **Rol** | **UZI-rolcode** |
|---|---|
| Arts | 01.000 |
| Medisch specialist | |
| Allergoloog | 01.002 |
| Anesthesioloog | 01.003 |
| Cardioloog | 01.010 |
| Cardiothoracaal chirurg | 01.011 |
| Dermatoloog | 01.012 |
| Arts v. maag-darm-leverziekten | 01.013 |
| Chirurg | 01.014 |
| Internist | 01.016 |
| Keel- neus en oorarts | 01.018 |
| Kinderarts | 01.019 |
| Arts klinische chemie | 01.020 |
| Klinisch geneticus | 01.021 |
| Klinisch geriater | 01.022 |
| Longarts | 01.023 |
| Arts microbioloog | 01.024 |
| Neurochirurg | 01.025 |
| Neuroloog | 01.026 |
| Nucleair geneeskundige | 01.030 |
| Oogarts | 01.031 |
| Orthopedisch chirurg | 01.032 |
| Patholoog | 01.033 |
| Plastisch chirurg | 01.034 |
| Psychiater | 01.035 |
| Radioloog | 01.039 |
| Radiotherapeut | 01.040 |
| Reumatoloog | 01.041 |
| Revalidatiearts | 01.042 |
| Uroloog | 01.045 |
| Gynaecoloog | 01.046 |
| Zenuwarts | 01.050 |
| Internist-allergoloog | 01.062 |
| Spoedeisende hulp arts | 01.071 |
| Sportarts | 01.074 |
| Kaakchirurg | 02.054 |
| | |
| Physician Assistant | 81.000 |
| Verpleegkundig specialist AGZ | 30.076 |
| Verpleegkundig specialist geestelijke gezondheidszorg | 30.069 |

* Bij Pull: Wanneer de brondossierhouder géén grondslag (in de vorm van een authorization_base) heeft afgegeven dient de brondossierhouder de raadplegende gebruiker (van de ontvangende zorgaanbieder) op basis van de rolcode geautoriseerd te worden. Dit geldt bijvoorbeeld bij een directe bevraging/direct pull. Deze codes dienen meegegeven te worden in autorization grant indien de raadplegende partij dus geen authorization base heeft ontvangen: [10.4.2 \| TTA FHIR - Authorization](/afsprakenstelsel/10-4-2-tta-fhir-authorization/)

* Bij Notified Pull: Wanneer het verzenden wordt gedaan via het notified pull communicatiepatroon dient de gebruiker die de notificatie verstuurt hiervoor geautoriseerd te zijn. Een brondossierhouder zal deze autorisatieregels dus moeten toepassen bij het verzenden van de BgZ. Als de raadplegende partij de grondslag (authorization base) gebruikt bij het aanvragen van een access token dan hoeft een bron alleen nog maar te toetsen of deze grondslag (authorization base) daadwerkelijk is uitgegeven aan de betreffende raadplegende partij en hoeft er niet op basis van de rolcode van de raadpleger geautoriseerd te worden (zoals bij Pull wél het geval is. De afspraak hierbij is dat de bron kan vertrouwen dat de ontvangende zorgaanbieder de afgesproken autorisatierichtlijn intern toepast.
