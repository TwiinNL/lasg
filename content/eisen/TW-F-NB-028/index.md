---
title: "Versleutel vertrouwelijke informatie"
uid: "TW-F-NB-028"
knooppunt: "Eis"
slug: "tw-f-nb-028"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Gevoelige informatie MOET versleuteld worden via kanaalversleuteling conform de eisen in 10.1.12"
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
referenties:
  - { titel: "NCSC: Maak je organisatie quantumveilig", link: "https://www.ncsc.nl/quantumveilige-cryptografie/maak-je-organisatie-quantumveilig" }
relaties:
  - { type: conform, doel: EXT-NEN7510-1, versie: "2024", toelichting: "Controls A.8.24" }
  - { type: verwijst_naar, doel: TW-AF-GF-001 }
  - { type: verwijst_naar, doel: TW-AF-TA-001 }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
De volgende best practices ZOUDEN geïmplementeerd MOETEN worden:

* Genereer private Keys uitsluitend in HSMs
* Wissel sleutels uit op een veilige manier
* Pas Bring Your Own Key toe bij leveranciers
* Gebruik quantum-safe encryptie
* Ondersteun crypto-agility.
