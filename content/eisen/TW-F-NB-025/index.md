---
title: "Filter netwerk verkeer"
uid: "TW-F-NB-025"
knooppunt: "Eis"
slug: "tw-f-nb-025"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Het netwerkverkeer tussen de GTK's MOET gefilterd worden met de volgende eisen:\n\n* Sta alleen inkomend/uitgaand verkeer van/naar bekende GTK's toe\n* Zorg dat alle gepubliceerde DNS-records met relevantie voor Veilig Netwerk DNSSEC-ondertekend en valideerbaar zijn\n* DNS clients checken valideren DNSSEC."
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
  - { type: vereist, doel: TW-F-NB-050 }
  - { type: vereist, doel: TW-F-NB-051 }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
