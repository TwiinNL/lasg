---
title: "IHE ITI-20 | Record Audit Event"
slug_ta: "ihe-iti-20-record-audit-event"
weight: 159
parent: "10-6-4-logging"
ancestors: ["10-technische-kern", "10-6-kern-volume-2b-transactions-gf", "10-6-4-logging"]
prev: "10-6-4-logging"
next: "ihe-iti-81-retrieve-audit-record"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/ihe-iti-20-record-audit-event.md"
stelselversie: "2.0.0"
---
## Scope

At every non-logging transaction an audit event is recorded and sent to the Audit Record Repository.

## Referenced standards

| | |
|---|---|
| RFC5424 | The Syslog Protocol. |
| RFC5425 | Transmission of Syslog Messages over TLS |
| RFC5426 | Transmission of Syslog Messages over UDP |
| RFC7525 | Recommendations for Secure Use of Transport Layer Security (TLS) and Datagram Transport Layer Security (DTLS) |
| DICOM | DICOM PS3.15 Annex A.5 <http://medical.nema.org/medical/dicom/current/output/chtml/part15/sect_A.5.html> |
| ASTM E2147-01 | Standard Specification for Audit and Disclosure Logs for Use in Health Information Systems |
| NIST SP 800-92 | Guide to Computer Security Log Management. |
| W3C XML 1.0 | Extensible Markup Language (XML) 1.0 |
| *HL7 FHIR* | *Release 4* [*http://hl7.org/fhir/R4/index.html*](http://hl7.org/fhir/R4/index.html) |
| *RFC4627* | *The application/json Media Type for JavaScript Object Notation (JSON)* |

## Messages

### Send Audit Event -- Syslog Interaction

> [!NOTE]
>

> [!NOTE]
> For more technical specification, see the original document: <https://profiles.ihe.net/ITI/TF/Volume2/ITI-20.html>
>
> NB: This transaction is always performed in combination with the [transaction ITI-40](/afsprakenstelsel/ihe-iti-40-provide-x-user-assertion/) where user data is added in a SAML token.
>
> NB: All transactions are logged with an ITI-20 audit transaction, see IHE:ITI volume 2 for the correct implementation.
>
> ***Send Audit Resource Rerquest Message - FHIR Feed Interaction***
>
> > [!INFO]
> >
>
> > [!INFO]
> > This is part of the ITI TF Supplement: Add RESTful ATNA (Query and Feed) - Status: Trial Implementation
>
> > [!NOTE]
> > For more technical specification, see the original document: paragraph 3.20.4.2 of <https://www.ihe.net/uploadedFiles/Documents/ITI/IHE_ITI_Suppl_RESTful-ATNA.pdf>

***Send Audit Bundle Request Message - FHIR Feed Interaction***
This is part of the ITI TF Supplement: Add RESTful ATNA (Query and Feed) - Status: Trial Implementation
For more technical specification, see the original document: paragraph 3.20.4.3 of <https://www.ihe.net/uploadedFiles/Documents/ITI/IHE_ITI_Suppl_RESTful-ATNA.pdf>
