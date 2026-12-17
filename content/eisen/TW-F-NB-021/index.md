---
title: "Netwerk segmentatie"
uid: "TW-F-NB-021"
knooppunt: "Eis"
slug: "tw-f-nb-021"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Netwerk segmentatie MOET toegepast zijn waarbij de volgende eisen zijn meegenomen:\n\n* Internet-facing netwerkcomponenten staan in een DMZ\n* Netwerkzones zijn logisch gescheiden door firewalls\n* ACLs hebben \"deny by default\" policies\n* Isoleer zoveel mogelijk datastromen"
functie: ["Netwerkbeveiliging"]
rol: ["GTK"]
actor: []
toepassing: ["BgZ Correspondentie"]
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Externe verklaring"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-netwerkbeveiliging.md"
opgenomen_in: ["eisen-netwerkbeveiliging", "pve-netwerkbeveiliging", "z1-5-10-bgz-netwerkbeveiligingseisen", "z3-5-10-cor-netwerkbeveiligingseisen"]
relaties:
  - { type: conform, doel: EXT-NEN7510-1, versie: "2024", toelichting: "Controls A.8.22" }
  - { type: verwijst_naar, doel: TW-AF-TA-001 }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
