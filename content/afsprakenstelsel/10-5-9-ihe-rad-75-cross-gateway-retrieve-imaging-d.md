---
title: "10.5.9 | IHE RAD-75 | Cross Gateway Retrieve Imaging Document Set"
slug_ta: "10-5-9-ihe-rad-75-cross-gateway-retrieve-imaging-d"
weight: 135
parent: "10-5-kern-volume-2a-transactions-cp"
ancestors: ["10-technische-kern", "10-5-kern-volume-2a-transactions-cp"]
prev: "10-5-8-ihe-iti-39-cross-gateway-retrieve"
next: "10-5-10-ihe-iti-90-get-healthcare-service"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-5-9-ihe-rad-75-cross-gateway-retrieve-imaging-d.md"
stelselversie: "2.0.0"
---
## Scope

This transaction is used by the Requesting GTK to retrieve images from sources behind Responding GTK's. Prior to this transaction, the '[10.5.7 \| IHE ITI-38 \| Cross Gateway Query](/afsprakenstelsel/10-5-7-ihe-iti-38-cross-gateway-query/) is used for the necessary information (specifically the metadata of the KOS Objects and the KOS objects of the set of images to be requested)

## Use Case Roles

![10.5.9 IHE RAD-75.bmp](/images/ta200/3c2b4af1-10.5.9-IHE-RAD-75.bmp)

This transaction uses SOAP v1.2 and Synchronous Web Services.

## Referenced standards

Implementers of this transaction shall comply with all requirements described in [Web Services for IHE Transactions.](https://profiles.ihe.net/ITI/TF/Volume2/ch-V.html#Appendix%20V)

|---|---|
| ebRIM | OASIS/ebXML Registry Information Model v3.0 |
| ebRS | OASIS/ebXML Registry Services Specifications v3.0 |
| ITI TF-3:4 | Metadata in Document Sharing profiles |
| MTOM | SOAP Message Transmission Optimization Mechanism <http://www.w3.org/TR/soap12-mtom/> |
| XOP | XML-binary Optimized Packaging http://www.w3.org/TR/2005/REC-xop10-20050125/ |

## Messages

### Cross Gateway Retrieve Imaging Document Set

For more technical specification, see the original document:

<https://www.ihe.net/uploadedFiles/Documents/Radiology/IHE_RAD_TF_Vol2.pdf>

<https://www.ihe.net/uploadedFiles/Documents/Radiology/IHE_RAD_TF_Vol3.pdf>

NB: This transaction is always performed in combination with the transaction ITI-40 where user data is added in a SAML token.

NB: All transactions are logged with an ITI-20 audit transaction, see IHE:ITI volume 2 for the correct implementation."
