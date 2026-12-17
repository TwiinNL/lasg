---
title: "Z1.5.2 | BgZ: Ketentest-eisen"
slug_ta: "z1-5-2-bgz-ketentest-eisen"
weight: 211
parent: "z1-5-bgz-eisen"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-5-bgz-eisen"]
prev: "z1-5-1-bgz-validatie-eisen"
next: "z1-5-3-bgz-notified-pull-eisen"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-5-2-bgz-ketentest-eisen.md"
stelselversie: "2.0.0"
---
De eisen in dit hoofdstuk zijn niet nodig voor de Twiin-validatie van de zorgtoepassing. Deze eisen zijn wel nodig om te voldoen aan de ketentest, de informatiestandaard, de VIPP-eisen en eventuele andere functionele eisen. Toelichting over de opgenomen attributen is te vinden onder [1.3 \| Schrijfwijze van objecten](/afsprakenstelsel/1-3-schrijfwijze-van-objecten/).

## BgZ: Ketentest-eisen

| **TW-T-BgZ-014** | **Informatie beschikbaarstellen conform BgZ-specificatie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET informatie beschikbaar stellen conform de BgZ-specificatie op basis van zibs versie 2017. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Toepassing** | BgZ |
| **Referenties** | [Registratie aan de bron: BgZ Specificatie gebaseerd op zibs release 2017](https://www.registratieaandebron.nl/pdf/BgZ_specificatie_obv_zibs_2017_v1.1.pdf) · [FO Nictiz](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-015** | **Informatie opvragen conform BgZ-specificatie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger MOET informatie kunnen opvragen die voldoet aan de BgZ specificatie op basis van zibs versie 2017. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Toepassing** | BgZ |
| **Referenties** | [Registratie aan de bron: BgZ Specificatie gebaseerd op zibs release 2017](https://www.registratieaandebron.nl/pdf/BgZ_specificatie_obv_zibs_2017_v1.1.pdf) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-016** | **Gegevens vastleggen als zibs** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor het vastleggend systeem 'achter' de GTK Verzender geldt: Het EPD MOET nieuwe gegevens, die vastgelegd worden als gevolg van een behandeling in de eigen instelling, vastleggen als zibs voor zover de gegevens onderdeel kunnen zijn van een later aan te maken BgZ. |
| **Vereiste** | MOET |
| **Actor** | EPD Verzender |
| **Toepassing** | BgZ |
| **Referenties** | [Registratie aan de bron: BgZ Specificatie gebaseerd op zibs release 2017](https://www.registratieaandebron.nl/pdf/BgZ_specificatie_obv_zibs_2017_v1.1.pdf) · [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-017** | **Vastgelegde gegevens voorzien van metagegevens** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor het vastleggend systeem 'achter' de GTK Verzender geldt: Het EPD MOET nieuwe gegevens die vastgelegd worden als zibs voorzien van metagegevens. |
| **Toelichting** | Daarbij moet alle velden die gevuld zijn in de Metagegevens tabel gevuld worden voor nieuwe zibs. Velden die leeg zijn in de metagegevens tabel mogen gevuld worden, maar dat hoeft niet. Vastleggen gebeurt zoveel mogelijk automatisch, bijvoorbeeld door huidige datumtijd te gebruiken. De datumtijd en zorgverlener kunnen onderdeel zijn van de zib (zo kent de zib Verrichting een Uitvoerder en een VerrichtingStartDatum). Waar dat niet het geval is, worden de BasisElementen gebruikt. In dat geval kan de ingelogde zorgverlener Auteur zijn en de huidige datumtijd gebruikt worden. |
| **Vereiste** | MOET |
| **Actor** | EPD Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Registratie aan de bron: BgZ Specificatie gebaseerd op zibs release 2017](https://www.registratieaandebron.nl/pdf/BgZ_specificatie_obv_zibs_2017_v1.1.pdf) · [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-018** | **BgZ kunnen versturen** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET een BgZ kunnen sturen bij verwijzing naar een andere zorginstelling of zorgverlener. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-019** | **Verwijsbrief kunnen versturen** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET een verwijsbrief in document-formaat kunnen sturen bij verwijzing naar een andere zorginstelling of zorgverlener. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-020** | **Zorginstelling kunnen kiezen bij verwijzing** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Een Verwijzer (zorgverlener) MOET een andere zorginstelling kunnen kiezen om een BgZ en/of correspondentie mee te delen, met eventueel specialisme. |
| **Vereiste** | MOET |
| **Bedrijfsrol** | Verwijzer |
| **Rol** | GTK |
| **Actor** | GTK Verzender EPD Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-021** | **BgZ beschikbaarstellen bij opvraging** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender als beantwoorder MOET de mogelijkheid bieden om op een opvraging een BgZ beschikbaar te stellen. |
| **Vereiste** | MOET |
| **Bedrijfsrol** | Verwijzer |
| **Rol** | GTK |
| **Actor** | GTK Verzender EPD Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-022** | **Toevoegen metagegevens bij EPD** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor het vastleggend systeem 'achter' de GTK Verzender geldt: Een EPD MOET metagegevens toevoegen aan een BgZ. |
| **Toelichting** | Voor zibs die aangemaakt zijn na implementatie van de informatiestandaard zijn dat minimaal alle velden die gevuld zijn in de Metagegevens tabel. Voor historische zibs worden de metagegevens zo goed mogelijk gevuld. |
| **Vereiste** | MOET |
| **Actor** | EPD Verzender |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-023** | **Beschrijven van ondersteuning zib-secties** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender en GTK Ontvanger MOETEN beschrijven welke secties en welke zibs van de BgZ wel en niet ondersteund worden. |
| **Toelichting** | Deze documentatie moet beschikbaar zijn bij kwalificatie en voor ketenpartners. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger GTK Verzender |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-024** | **Metagegevens meezenden** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET, wanneer een gegevenselement van elders betrokken is en er zijn metagegevens op zib-niveau opgeslagen, deze metagegevens mee zenden. |
| **Toelichting** | Bijvoorbeeld: medicatie is opgehaald van het LSP en de identificaties van de LSP-bevraging zitten in het EPD, dan dienen deze meegezonden te worden. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-025** | **Andere gegevens niet meezenden** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender: Wanneer een gegevenselement van elders betrokken is, en er zijn geen metagegevens opgeslagen, dan MOGEN deze NIET meegezonden worden. |
| **Toelichting** | Bijvoorbeeld: medicatie is overgenomen van een papieren AMO (Actueel Medicatie Overzicht). Op een AMO staan geen metagegevens op rij-niveau. Deze kunnen dus niet opgeslagen en meegestuurd worden. Er moet geen eigen identificatie aangemaakt worden wanneer het medicatievoorschrift elders is opgesteld. |
| **Vereiste** | MAG NIET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-026** | **Meezenden van persistente gegevens (bij volgende bevraging)** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender: Wanneer het gegevenselement niet van elders betrokken is, en het systeem kan persistente identificaties (die bij een volgende bevraging hetzelfde zijn) aanmaken, dan MOETEN deze meegezonden worden. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-027** | **Niet meezenden van niet-persistente gegevens** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender: Wanneer het gegevenselement niet van elders betrokken is, en het systeem kan geen persistente identificaties aanmaken, dan ZOUDEN GEEN identificaties MOGEN worden meegezonden. |
| **Toelichting** | Andere metagegevens mogen wel meegestuurd worden. Deze situatie is niet wenselijk en dient uitgefaseerd te worden, maar is zeker voor historische gegevens niet uit te sluiten. |
| **Vereiste** | ZOU NIET MOETEN |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-028** | **Geen identificaties meesturen bij geen onderscheid** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender: Wanneer het systeem geen onderscheid kan maken tussen eigen en van elders betrokken informatie, ZOUDEN GEEN identificaties MOGEN worden meegezonden. |
| **Toelichting** | Deze situatie is niet wenselijk en dient uitgefaseerd te worden. |
| **Vereiste** | ZOU NIET MOETEN |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-029** | **Mogelijkheid tot opvragen BgZ** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger MOET de mogelijkheid bieden om een BgZ op te vragen bij een beschikbaarstellend EPD. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-030** | **Mogelijkheid tot kiezen te bevragen zorginstelling** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Use case "Opvraging BgZ bij eerdere behandelaar": Een zorgverlener MOET een te bevragen zorginstelling kunnen kiezen, ofwel een lijst tonen met alle beschikbare BgZ's in een repository. |
| **Vereiste** | MOET |
| **Bedrijfsrol** | Nieuwe behandelaar |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-031** | **Tonen van ontvangen correspondentie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: een EPD MOET ontvangen correspondentie kunnen tonen aan de zorgverlener. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [Z3.1.1 \| Uitwisseling correspondentie bij verwijzing of overdracht](/afsprakenstelsel/z3-1-1-uitwisseling-correspondentie-bij-verwijzing/) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-032** | **Informeren over ontvangen notificatie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Het EPD MOET de betrokken afdelingen (administratief en/of specialisme) kunnen verwittigen van een ontvangen notificatie, waarna passende afhandeling daarvan plaats kan vinden. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-033** | **Tonen van ontvangen BgZ** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Een EPD MOET alle informatie die via een BgZ ontvangen wordt kunnen tonen aan de zorgverlener. |
| **Toelichting** | De informatie die getoond wordt, moet uit de gestructureerde zibs in de BgZ getoond worden waar deze aanwezig zijn. Het gaat niet om het inzien van een PDF of tekstuele secties uit een document. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-034** | **Beschrijven mogelijkheden tot hergebruik** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger en de systemen 'achter' GTK Ontvanger MOETEN beschrijven welke mogelijkheden ze wel en niet bieden betreffende hergebruik. |
| **Toelichting** | Deze documentatie moet beschikbaar zijn bij kwalificatie en voor ketenpartners. |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-035** | **Overnemen BgZ bij medische relevantie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Een EPD MOET in staat zijn een ontvangen of geraadpleegde BgZ over te nemen wanneer dat medisch relevant is. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-036** | **Overnemen verwijsbrief bij medische relevantie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Een EPD MOET in staat zijn een ontvangen of geraadpleegde verwijsbrief over te nemen wanneer dat medisch relevant is. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-037** | **Overnemen van gegevens als discrete zibs** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Een EPD dat gegevens overneemt MOET deze overnemen als discrete zibs. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-038** | **Overgenomen zibs kunnen ontsluiten** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Een EPD dat zibs overneemt MOET deze ook weer als zibs kunnen ontsluiten. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Systemen en systeemrollen](https://informatiestandaarden.nictiz.nl/wiki/bgz:V1.1.0_Ontwerp_BgZ_MSZ#Systemen_en_systeemrollen) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-039** | **Metagegevens op document-niveau** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Een EPD MOET metagegevens op document-niveau op kunnen slaan. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-040** | **Metagegevens op zib-niveau opslaan bij ontvangen** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Een EPD MOET metagegevens op zib-niveau op kunnen slaan. |
| **Toelichting** | Wanneer deze aanwezig zijn, is opslaan van document-metagegevens optioneel. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-041** | **Metagegevens op zib-niveau bij overnemen** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Bij iedere overgenomen zib MOETEN de metagegevens worden opgeslagen. |
| **Toelichting** | Dit is minimaal: de instelling vanwaar de gegevens betrokken zijn; de gegevens die gevuld zijn in de Metagegevens tabel. |
| **Vereiste** | MOET |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-042** | **Overnemen van verantwoordelijke zorgverlener** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | Voor de systemen 'achter' GTK Ontvanger geldt: Daarnaast ZOU de verantwoordelijke zorgverlener MOETEN worden overgenomen wanneer deze in de zib of de metagegevens van de zib zit. |
| **Toelichting** | Bij historische of van oorspronkelijk elders betrokken gegevens kan deze zorgverlener niet altijd gevuld zijn. Daarnaast gaat het alleen om gegevens van de zorgverlener waar dit medisch relevant is. Bijvoorbeeld een voorschrijver van medicatie, steller van een diagnose of uitvoerder van een verrichting is relevant. Administratief personeel dat gegevens zoals contactpersonen invoert is dat niet. |
| **Vereiste** | ZOU MOETEN |
| **Actor** | EPD Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | [FO Nictiz: Metagegevens](https://informatiestandaarden.nictiz.nl/wiki/BgZ:V1.1.0_Ontwerp_BgZ_MSZ#Metagegevens_tabel) |
| **Toetsingscategorie** | Via Nictiz |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-043** | **Kunnen verzenden van BgZ en correspondentie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Verzender MOET de BgZ en correspondentie kunnen verzenden naar andere instellingen van Medisch Specialistische Zorg. |
| **Toelichting** | Zie Handreiking VIPP 5 assessments, bijlage II, paragraaf 1.5, alinea module 3 |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Verzender |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [NOREA VIPP 5 assessments](https://www.norea.nl/uploads/bfile/367e3045-86fc-49cb-8f01-0ef470105695) |
| **Toetsingscategorie** | Via programma |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-044** | **Kunnen ontvangen van BgZ en correspondentie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger MOET de BgZ en correspondentie kunnen ontvangen vanuit een andere instelling van Medisch Specialistische Zorg. |
| **Toelichting** | Zie Handreiking VIPP 5 assessments, bijlage II, paragraaf 1.5, alinea module 3 |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [NOREA VIPP 5 assessments](https://www.norea.nl/uploads/bfile/367e3045-86fc-49cb-8f01-0ef470105695) |
| **Toetsingscategorie** | Via programma |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-045** | **Secties van BgZ kunnen ontvangen en hergebruiken** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | GTK Ontvanger en de systemen achter GTK Ontvanger (bijvoorbeeld het EPD) MOETEN aangewezen of gekozen secties van de BgZ kunnen ontvangen en hergebruiken vanuit een andere instelling van Medisch Specialistische Zorg. |
| **Toelichting** | Zie Handreiking VIPP 5 assessments, bijlage II, paragraaf 1.5, alinea module 3 |
| **Vereiste** | MOET |
| **Rol** | GTK |
| **Actor** | GTK Ontvanger EPD Ontvanger |
| **Toepassing** | BgZ |
| **Referenties** | [NOREA VIPP 5 assessments](https://www.norea.nl/uploads/bfile/367e3045-86fc-49cb-8f01-0ef470105695) |
| **Toetsingscategorie** | Via programma |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-046** | **Procedures rondom uitwisselen van BgZ en correspondentie** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | De Twiin Deelnemer (zorgorganisatie) MOET procedures rondom het uitwisselen van de BgZ en correspondentie met andere instellingen van Medisch Specialistische Zorg hebben beschreven en geïmplementeerd. |
| **Toelichting** | Zie Handreiking VIPP 5 assessments, bijlage II, paragraaf 1.5, alinea module 3 |
| **Vereiste** | MOET |
| **Rol** | Twiin Deelnemer |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [NOREA VIPP 5 assessments](https://www.norea.nl/uploads/bfile/367e3045-86fc-49cb-8f01-0ef470105695) |
| **Toetsingscategorie** | Via programma |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |

| **TW-T-BgZ-047** | **Opvragen relevante gegevens voor uitvoering** |
|---|---|
| **Status** | Normatief |
| **Omschrijving** | De nieuwe behandelaar MAG alleen de gegevens opvragen die relevant zijn voor de uitvoering van de nieuwe behandelrelatie. |
| **Toelichting** | De nieuwe behandelaar (en de zorgorganisatie waarvan zij/hij deel uitmaakt) is ervoor verantwoordelijk om dataverzoeken proportioneel te houden. |
| **Vereiste** | MAG |
| **Bedrijfsrol** | Nieuwe behandelaar |
| **Rol** | GTK |
| **Patroon** | Notified Pull |
| **Actor** | GTK Ontvanger EPD Ontvanger |
| **Toepassing** | BgZ Correspondentie |
| **Referenties** | [10.3.1 \| TTA FHIR - Notified pull](/afsprakenstelsel/10-3-1-tta-fhir-notified-pull/) |
| **Toetsingscategorie** | Via (kwaliteits)richtlijn |
| **Toetsingsvorm** | (Keten)test |
| **Niveau** | Specifiek |
