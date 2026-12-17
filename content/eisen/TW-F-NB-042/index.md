---
title: "Authenticeren met PKI"
uid: "TW-F-NB-042"
knooppunt: "Eis"
slug: "tw-f-nb-042"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Om zich te kunnen authenticeren, MOETEN alle systemen betrokken bij transacties in het kader van Twiin een geldig PKIo-certificaat overleggen. Gebruikte PKIo-certificaten dienen te zijn uitgegeven onder de CA \"Staat der Nederlanden Private Services CA -- G1\". Deze omvatten:\n\n* UZI-servercertificaat of\n* PKIoverheid Private Services CA -- G1 certificate"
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
  - { type: verwijst_naar, doel: TW-AF-TA-001 }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Het betreft de systemen in de rol van token-server en -client, notification-server en -client en resource-server en -client. Voor het JWKS-endpoint geldt dit alleen voor het servercertificaat; een clientcertificaat wordt daar niet gevraagd (zie [TW-F-NB-054](/eisen/tw-f-nb-054/)).
