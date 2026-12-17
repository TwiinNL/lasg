---
title: "Volgen TLS-richtlijnen NCSC"
uid: "TW-F-NB-044"
knooppunt: "Eis"
slug: "tw-f-nb-044"
status: "Normatief"
vereiste: "MOET"
omschrijving: "GTK's MOETEN gebruik maken van TLS-versies en -algoritmen die zijn geclassificeerd als beveiligingsniveau \"goed\" in de ICT-beveiligingsrichtlijnen voor Transport Layer Security (TLS), 2025-5 van het NCSC. Dit geldt voor alle TLS-verbindingen tussen GTK's, ook die met het JWKS-endpoint ([TW-F-NB-054](/eisen/tw-f-nb-054/)). Zij MOETEN gebruik maken van de volgende cryptografische algoritmes:\n\n* Certificate Verification: ECDSA, RSA en EdDSA\\*\n* Key exchange: ECDHE\\* is afgewaardeerd van goed naar voldoende. Met X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 zijn er alternatieven, maar deze algoritmes zijn (relatief) nieuw en maken nog geen deel uit van de TLS standaarden. ECDHE moet daarom nog gebruikt worden.\n* Bulk encryption: AES-256-GCM of ChaCha20-Poly1305\n* Hash functions: SHA-512 of SHA-384 of SHA-256"
functie: ["Netwerkbeveiliging"]
rol: ["GTK"]
actor: ["GTK Ontvanger", "GTK Verzender"]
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
  - { type: conform, doel: EXT-NCSC-TLS }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Het is verplicht om alle algoritmen aan te bieden die in de genoemde richtlijnen als "goed" zijn geclassificeerd. Hiermee wordt er voor gezorgd dat wanneer onverhoopt een algoritme in veiligheidsniveau daalt er andere alternatieven overblijven van niveau goed. \*Deze algoritmen zijn afgewaardeerd naar beveiligingsniveau 'voldoende'. Maar zijn geen (beschikbare) varianten die geclassificeerd zijn met beveiligingsniveau 'goed'. Hierdoor is het noodzakelijk om ook deze algoritmen op het niveau 'voldoende' te gebruiken.
