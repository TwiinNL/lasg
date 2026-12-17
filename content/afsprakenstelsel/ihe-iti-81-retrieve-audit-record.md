---
title: "IHE ITI-81 | Retrieve Audit Record (Informative)"
slug_ta: "ihe-iti-81-retrieve-audit-record"
weight: 160
parent: "10-6-4-logging"
ancestors: ["10-technische-kern", "10-6-kern-volume-2b-transactions-gf", "10-6-4-logging"]
prev: "ihe-iti-20-record-audit-event"
next: "ihe-iti-82-retrieve-syslog-event"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/ihe-iti-81-retrieve-audit-record.md"
stelselversie: "2.0.0"
---
> [!WARNING]
>
> This transaction is informative. Not for implementation in the current release of Twiin.

## Scope

An Audit Viewer requests (a selection of) audit events from the Audit Record Repository based on FHIR.

## Referenced standards

| | |
|---|---|
| RFC2616 | IETF Hypertext Transfer Protocol -- HTTP/1.1 |
| RFC4627 | The application/json Media Type for JavaScript Object Notation (JSON) |
| RFC6585 | IETF Additional HTTP Status Codes |
| RFC5424 | The Syslog Protocol |
| RFC3339 | Date and Time on the Internet: Timestamps |
| HL7 FHIR | Release 4 <http://hl7.org/fhir/R4/index.html> |

## Messages

**Retrieve ATNA Audit Events Message**

> [!INFO]
> This is part of the ITI TF Supplement: Add RESTful ATNA (Query and Feed) - Status: Trial Implementation

> [!NOTE]
> For more technical specification, see the original document: paragraph 3.81.4.1 of <https://www.ihe.net/uploadedFiles/Documents/ITI/IHE_ITI_Suppl_RESTful-ATNA.pdf>
