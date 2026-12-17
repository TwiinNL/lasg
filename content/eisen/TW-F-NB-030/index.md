---
title: "Credential bescherming"
uid: "TW-F-NB-030"
knooppunt: "Eis"
slug: "tw-f-nb-030"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Authenticatiegegevens (credentials) MOETEN worden beschermd tegen ongeautoriseerde toegang, uitlezen, onderschepping en hergebruik. Systemen MOETEN hiervoor passende beveiligingsmaatregelen toepassen, waaronder het beveiligen van opgeslagen authenticatiegegevens en het voorkomen van onveilige opslag in caches, ongeacht het gebruikte besturingssysteem."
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
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Voor Windows-systemen kan dit worden gerealiseerd door het activeren van Windows Credential Guard en het beperken of uitschakelen van cached credentials, voor zover dit van toepassing en technisch mogelijk is.Voor andere besturingssystemen MOETEN gelijkwaardige beveiligingsmaatregelen worden toegepast.
