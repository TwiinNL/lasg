---
title: "10.5.8 | IHE ITI-39 | Cross Gateway Retrieve"
slug_ta: "10-5-8-ihe-iti-39-cross-gateway-retrieve"
weight: 134
parent: "10-5-kern-volume-2a-transactions-cp"
ancestors: ["10-technische-kern", "10-5-kern-volume-2a-transactions-cp"]
prev: "10-5-7-ihe-iti-38-cross-gateway-query"
next: "10-5-9-ihe-rad-75-cross-gateway-retrieve-imaging-d"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-5-8-ihe-iti-39-cross-gateway-retrieve.md"
stelselversie: "2.0.0"
---
## Scope

This transaction is used by the Requesting GTK to retrieve one of more documents from the Responding GTK.

## Use Case Roles

![10.5.8 IHE ITI-39 Cross Gateway Retrieve.bmp](/images/ta200/fb2716f8-10.5.8-IHE-ITI-39-Cross-Gateway-Retrieve.bmp)

This transaction uses SOAP v1.2 and Synchronous Web Services.

## Referenced standards

Implementers of this transaction shall comply with all requirements described in [Web Services for IHE Transactions.](https://profiles.ihe.net/ITI/TF/Volume2/ch-V.html#Appendix%20V)

|---|---|
| ebRIM | OASIS/ebXML Registry Information Model v3.0 |
| ebRS | OASIS/ebXML Registry Services Specifications v3.0 |
| ITI TF-3:4 | Metadata used in Document Sharing profiles |
| MTOM | SOAP Message Transmission Optimization Mechanism <http://www.w3.org/TR/soap12-mtom/> |

## Messages

### Cross Gateway Retrieve

For more technical specification, see the original document: <https://profiles.ihe.net/ITI/TF/Volume2/ITI-39.html>

NB: This transaction is always performed in combination with the [transaction ITI-40](/afsprakenstelsel/ihe-iti-40-provide-x-user-assertion/) where user data is added in a SAML token.

NB: All transactions are logged with an ITI-20 audit transaction, see IHE:ITI volume 2 for the correct implementation."
