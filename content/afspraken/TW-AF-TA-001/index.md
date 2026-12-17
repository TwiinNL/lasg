---
title: "Network level security (mTLS 1.3)"
uid: "TW-AF-TA-001"
knooppunt: "Afspraak"
soort_afspraak: "TA"
slug: "tw-af-ta-001"
samenvatting: "Wederzijds geauthenticeerde TLS 1.3 (mTLS) tussen GTK's met PKIoverheid-certificaten en CRL/OCSP-controle."
status: "Normatief"
reikwijdte: "generiek"
versie: "2.0.0"
ingang_stelselversie: "2.0.0"
functie: ["Netwerkbeveiliging", "Authenticatie"]
beheerder: ["Twiin"]
auteur: ["Working Group TA"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-4-8-netwerk-level-security.md"
relaties:
  - { type: bestaat_uit, doel: TW-EB-NB-TLS, versie: "1.0" }
  - { type: afgeleid_van, doel: TW-AF-GF-001 }
  - { type: conform, doel: EXT-NCSC-TLS, versie: "2025-05" }
  - { type: conform, doel: EXT-RFC8705 }
  - { type: conform, doel: EXT-PKIO-CPS, versie: "5.4" }
wijzigingssoort: "redactioneel"
opvolging: []
---

The network connections between GTK's must be secure and systems must authenticate each other to create trust. Therefore, mutual TLS must be used between GTKs.

In a secure network, certificates play a crucial role by enabling the establishment of secure connections using TLS. They also ensure the authenticity and integrity of data in transit.

Both the Sending System and Receiving System expose endpoints that must be protected from unauthorized and malicious interactions. More specifically, access control measures must be applied to the following endpoints:

* JWKS endpoint
* Token endpoint
* Receiving System: Notification endpoint
* Sending System: Resource endpoint

These endpoints can either be RESTful or SOAP based. Mutual TLS shall be used to protect all these endpoints (authentication, encryption, integrity and protection against replay attacks).

## Network level security: mTLS 1.3

At the network level, mutual TLS (mTLS) must be applied. The TLS-implementation must comply with the security level "Good" as specified by the National Cyber Security Centre (NCSC). At the time of writing, the NCSC Security guidelines for Transport Layer Security 2025-05 require version 1.3 of the TLS standard for the security level "Good".

The exchange of a client certificate during the mTLS handshake does not only enable the server to authenticate the client on network level, but it also enables the server to issue certificate bound access tokens as specified in RFC 8705 as an additional security measure on application level.

### CRL / OCSP / CPS

The validity of a certificate shall be verified using a CRL, OCSP, or CPS check. A determined validity may be relied upon for a maximum of one hour, after which the verification must be performed again. If the validity of a certificate cannot be established, the connection shall be terminated, as it shall also be terminated if the certificate is found to be invalid.

## PKIoverheid

Both the client and server certificates must be PKIo-certificates that are issued under the CA "Staat der Nederlanden Private Services CA -- G1" (this includes UZI server certificates issued by UZI-registry (CIBG)).

## Eisen in deze afspraak

{{< eisen bundel="TW-EB-NB-TLS" >}}
