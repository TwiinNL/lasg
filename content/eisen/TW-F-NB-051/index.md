---
title: "Controleren ondertekenning DNSSEC"
uid: "TW-F-NB-051"
knooppunt: "Eis"
slug: "tw-f-nb-051"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Elk GTK, in zijn rol als DNS resolver in het Domain Name System, MOET controleren of de ontvangen name records zijn voorzien van ondertekening volgens DNSSEC en valideert deze volgens DNSSEC. Indien deze controle en validatie niet beide slagen, ziet hij af van verbinding met de betreffende hostname."
functie: ["Netwerkbeveiliging"]
rol: ["GTK"]
actor: []
toepassing: ["BgZ Correspondentie"]
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Zelfverklaring"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-netwerkbeveiliging.md"
opgenomen_in: ["eisen-netwerkbeveiliging", "pve-netwerkbeveiliging", "z1-5-10-bgz-netwerkbeveiligingseisen", "z3-5-10-cor-netwerkbeveiligingseisen"]
relaties:
  - { type: samenhang_met, doel: EXT-MEDMIJ-CORE }
  - { type: conform, doel: EXT-RFC5452 }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Het gebruik van DNSSEC vermindert de kwetsbaarheid van het Domain Name System voor bijvoorbeeld DNS spoofing.
