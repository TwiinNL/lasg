---
title: "Data-backup"
uid: "TW-F-NB-039"
knooppunt: "Eis"
slug: "tw-f-nb-039"
status: "Normatief"
vereiste: "ZOU MOETEN"
omschrijving: "Het backup-beleid ZOU de volgende eisen MOETEN bevattten:\n\n* Alle data (inclusief logging) en configuratie worden gebackupt\n* Backups worden dagelijks gecontroleerd of deze geslaagd zijn\n* Backups worden tenminste 2x per jaar getest\n* Backups worden Offsite bewaard\n* Backups worden versleuteld (AES-256) opgeslagen\n* Encryptie wordt toegepast voor transport"
functie: ["Netwerkbeveiliging"]
rol: ["GTK Leverancier"]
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
  - { type: conform, doel: EXT-NEN7510-1, versie: "2024", toelichting: "Controls A.8.13" }
  - { type: verwijst_naar, doel: TW-AF-TA-002 }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
