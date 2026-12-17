---
title: "10.7.1 | Document/beeld gebaseerde Metadata"
slug_ta: "10-7-1-document-beeld-gebaseerde-metadata"
weight: 169
parent: "10-7-kern-volume-3-content"
ancestors: ["10-technische-kern", "10-7-kern-volume-3-content"]
prev: "10-7-kern-volume-3-content"
next: "11-register-landelijke-afspraken"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-7-1-document-beeld-gebaseerde-metadata.md"
stelselversie: "2.0.0"
---
## Metadata geïndexeerde bevraging

> [!INFO]
> **Disclaimer**
>
> Voor de vulling van metadata is gebruik gemaakt van de Nictiz Metadataset: [XDS metadata - Nictiz](https://www.nictiz.nl/overzicht-van-standaarden/xds-metadata/). De Nictiz metadata set is document gebaseerd en niet 1 op 1 van toepassing op b.v. resource gebaseerde uitwisseling.
> **Disclaimer**

Bij Twiin beschrijven we de transacties **tussen** de GTK's, dit betekent dat er achter een GTK niet bepaald wordt 'hoe' documenten geclassificeerd moeten worden. Wanneer een GTK een antwoord teruggeeft op een [ITI-38 query](/afsprakenstelsel/10-5-7-ihe-iti-38-cross-gateway-query/), wordt er verwacht dat onderstaande metadata toegepast wordt.

Het [communicatiepatroon geïndexeerde bevraging](/afsprakenstelsel/10-1-2-communicatiepatroon-indexed-pull/) maakt gebruik van metadata. De metadata wordt gebruikt binnen een use case om informatie te vinden bij verschillende zorgaanbieders.

Binnen Twiin passen we voor document gebaseerde bevragingen de volgende metadata-velden toe. De invulling van deze metadata-velden is vastgesteld binnen de use case.

| | | |
|---|---|---|
| R | Verplichte waarde | |
| R3 | verplicht voor stable documents, verboden voor on demand documents | |
| O | Optioneel | |

| | | | |
|---|---|---|---|
| **IHE XDS-metamodel** | **Opt** | **voorbeeld** | **beschrijving** |
| DocumentEntry.author | R | ('Dr. Lewis Zimmerman') | Auteur van document |
| DocumentEntry.confidentialityCode | R | ('N\^\^2.16.840.1.113883.5.25') | vertrouwelijkheidsniveau |
| DocumentEntry.creationTime | R | 20100101230000 | Tijdstip waarop het document is gecreëerd |
| DocumentEntry.availabilityStatus | R | ('urn:oasis:names:tc:ebxml-regrep:StatusType:Approved') | De status van het document |
| DocumentEntry.patientId | R | '123456789\^\^\^\&2.16.840.1.113883.2.4.6.3\&ISO' | BSN van cliënt |
| DocumentEntry.referenceIdList | O | voor accesionnumer 642356235\^\^\^\&1.2.3.4.5.6\&ISO\^urn:ihe:iti:xds:2013:accession voor studyinstanceUID 1.2.840.113619.2.55.3.604688435.123.1\^\^\^\^urn:ihe:iti:xds:2016:studyInstanceUID | Koppeling met ander document of beeld. Dit nummer moet verplicht uniek zijn. Denk hierbij aan het accesion number icm het HL7 oid van het ziekenhuis. Het unieke studyinstance UID van een onderzoek (wanneer DICOM gerelateerd) kan ook gebruikt worden. |
| DocumentEntry.repositoryUniqueId | R | 1.1.4567332.1.1 | Identificeert document Archief |
| DocumentEntry.serviceStartTime | R | 20100101230000 | Start van onderzoek |
| DocumentEntry.serviceStopTime | R | 20100101230000 | Stop van onderzoek |
| DocumentEntry.uniqueId | R | 1.3.6.1.4.1.12559.11.13.2.1.231 | Identificeert document |
| DocumentEntry.practiceSettingCode | R | ('309964003\^\^2.16.840.1.113883.6.96') | Specialisme (in voorbeeld Radiology Department) |
| DocumentEntry.healthcareFacilityTypeCode | R | ('V4\^\^ 2.16.840.1.113883.2.4.15.1060') | Type ZA (Zie nictiz metadata) |
| DocumentEntry.formatCode | R | ('urn:ihe:rad:PDF\^\^1.3.6.1.4.1.19376.1.2.3') | Format van document |
| DocumentEntry.classCode | R | ('9491000146107\^\^2.16.840.1.113883.6.96') | Imaging Documentation |
| DocumentEntry.typeCode | R | ('722124004\^\^2.16.840.1.113883.6.96') | radiologisch verslag |
| DocumentEntry.mimeType | R | application/pdf text/xml | pdf cda |
| DocumentEntry.homeCommunityId | R | 1.2.3 | Identificatie van de community waar het document toegankelijk is |
| DocumentEntry.entryUUID | R | urn:uuid:e4ab13d9-f2f3-427f-8762-7bafc8a4f43c | Unieke identificatie van de DocumentEntry in de registry |
| DocumentEntry.hash | R3 | aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d | SHA-1-hash van de document inhoud |
| DocumentEntry.languageCode | R | nl-NL | Taal van het document |
| DocumentEntry.objectType | R | urn:uuid:7edca82f-054d-47f2-a032-9b2a5b5186c1 / urn:uuid:34268e47-fdf5-41a6-ba33-82133c465248 | Stable/On-Demand DocumentEntry |
| DocumentEntry.size | R3 | `28453` | Grootte van het document in bytes |
| DocumentEntry.sourcePatientId | R | `PAT98765^^^&amp;1.2.3.4.5.6.7.8.20&amp;ISO` | Lokale patiëntidentificatie bij de bron |

In het geval er DICOM beelden gedeeld worden is de volgende aanvullende metadata nodig.

| **Parameter** | **Opt** | **voorbeeld** | **beschrijving** |
|---|---|---|---|
| DocumentEntry.mimeType | R | application/dicom | Document type van het KOS object |
| DocumentEntry.eventCodeList | R | Dicom tag (0008,0060) (bijvoorbeeld MR) Anatomic Region | Geeft modaliteit aan Geeft lichaamsonderdeel aan |

## Toelichting algemene metadata

### *confidentialityCode*

Code om het vertrouwelijkheidsniveau van het document te classificeren. De Nictiz metadata schrijft voor welke codes er gebruikt kunnen worden. Het is aan de bronhouder van de data om te bepalen welke documenten er als 'normal' geclassificeerd worden en of er documenten of beelden zijn die een hoger vertrouwelijkheidsniveau nodig hebben.

#### *availabilityStatus*

Status van het document, kan de waarde 'Approved' of 'Deprecated' bevatten. Een deprecated document is een document dat vervangen is.

##### *referenceIdList*

De waarde in de referenceIdList wordt gebruikt om meerdere documenten aan elkaar te relateren. Meest praktische voorbeeld is het 'koppelen' van het verslag aan de beelden. IHE schrijft het volgende voor;

| |
|---|
| The referenceIdList may be populated with the Accession Number and assigning authority. |

Bron: [*https://www.ihe.net/uploadedFiles/Documents/Radiology/IHE_RAD_TF_Vol2.pdf*](https://www.ihe.net/uploadedFiles/Documents/Radiology/IHE_RAD_TF_Vol2.pdf) table 4.68.4.1.2.3-1

Door bovenstaand te volgen zal er een unieke waarde zijn om toe te kennen aan de referenceIdList. Op deze waarde zal niet specifiek gezocht worden. Het is een manier voor de brondossierhouder om de data gestructureerd aan te bieden. De Nictiz metadataset schrijft hier de waarden voor die gebruikt moeten worden.

##### *practiceSettingCode*

Beschrijft het (zorg)specialisme. Een raadpleger kan een specifieke vraag (query) stellen om enkel data terug te krijgen over een specifiek specialisme, of alle binnengekomen data filteren op een specifiek specialisme.

De Nictiz metadataset schrijft hier de waarden voor die gebruikt moeten worden.

##### *healthcareFacilityTypeCode*

Beschrijft het zorgaanbiedertype. Een raadpleger kan een specifieke vraag (query) stellen om enkel data terug te krijgen over een specifiek zorgaanbiedertype, of alle binnengekomen data filteren op een specifiek zorgaanbiedertype.

De Nictiz metadataset schrijft hier de waarden voor die gebruikt moeten worden.
