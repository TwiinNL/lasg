---
title: "Gelijke waardes in authentication_grant en access token request"
uid: "TW-P-NP-007"
knooppunt: "Eis"
slug: "tw-p-np-007"
status: "Normatief"
vereiste: "MOET"
omschrijving: "De GTK Verzender en GTK Ontvanger MOETEN ervoor zorgen dat het veld `sub` in de `authentication_grant` en het veld `client_id` in het access token request dezelfde waarde bevatten."
functie: []
rol: ["GTK"]
actor: ["GTK Ontvanger", "GTK Verzender"]
toepassing: ["BgZ Correspondentie"]
patroon: ["Notified Pull"]
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Technisch"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-notified-pull.md"
opgenomen_in: ["pve-notified-pull", "z1-5-3-bgz-notified-pull-eisen", "z3-5-3-cor-notified-pull-eisen"]
referenties:
  - { titel: "10.6.2.1 | Twiin-07 | Token Request", link: "/afsprakenstelsel/10-6-2-1-twiin-07-token-request/" }
relaties:
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
