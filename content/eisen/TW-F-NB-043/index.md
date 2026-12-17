---
title: "mTLS"
uid: "TW-F-NB-043"
knooppunt: "Eis"
slug: "tw-f-nb-043"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Alle endpoints die een GTK in het kader van Twiin aanbiedt aan andere GTK's MOETEN zijn beveiligd met Mutual Transport Layer Security (mTLS), met uitzondering van het JWKS-endpoint."
functie: ["Netwerkbeveiliging"]
rol: ["GTK"]
actor: []
toepassing: ["BgZ Correspondentie"]
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Technisch"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-netwerkbeveiliging.md"
opgenomen_in: ["eisen-netwerkbeveiliging", "pve-netwerkbeveiliging", "z1-5-10-bgz-netwerkbeveiligingseisen", "z3-5-10-cor-netwerkbeveiligingseisen"]
relaties:
  - { type: verwijst_naar, doel: TW-F-NB-054 }
  - { type: conform, doel: EXT-RFC8705 }
  - { type: vervangt, doel: TW-F-NB-045, toelichting: "PoC-aanname: 045 (vervallen) verwees al naar 043." }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Dit omvat in ieder geval het token-endpoint, het notification-endpoint en het resource-endpoint. Voor het JWKS-endpoint geldt [TW-F-NB-054](/eisen/tw-f-nb-054/).
