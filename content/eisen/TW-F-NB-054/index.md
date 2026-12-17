---
title: "TLS op JWKS-endpoint"
uid: "TW-F-NB-054"
knooppunt: "Eis"
slug: "tw-f-nb-054"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Het JWKS-endpoint van een GTK MOET worden aangeboden via TLS en MAG NIET om een clientcertificaat vragen."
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
  - { type: vereist, doel: TW-F-NB-042 }
  - { type: vereist, doel: TW-F-NB-044 }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Het servercertificaat voldoet aan [TW-F-NB-042](/eisen/tw-f-nb-042/) en de TLS-configuratie aan [TW-F-NB-044](/eisen/tw-f-nb-044/). De JWKS bevat alleen publieke sleutels, dus authenticatie van de client is niet nodig. Authenticatie van de server wel: wie de sleutelset kan vervalsen, kan tokens vervalsen.
