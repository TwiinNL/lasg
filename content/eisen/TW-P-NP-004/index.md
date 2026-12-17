---
title: "Aanmaken authorization_base"
uid: "TW-P-NP-004"
knooppunt: "Eis"
slug: "tw-p-np-004"
status: "Normatief"
vereiste: "MOET"
omschrijving: "De GTK Verzender MOET een digitale representatie van de in de context van een verwijzing veronderstelde toestemming aan kunnen maken (`authorization_base`)."
functie: []
rol: ["GTK"]
actor: ["GTK Verzender"]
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
  - { titel: "10.6.2.1 | Twiin-07 | Token Request | Authorization base", link: "/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-base" }
relaties:
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Omdat de `authorization_base` alleen door GTK Verzender wordt verwerkt, worden de vorm en inhoud ervan bepaald door GTK Verzender. GTK Ontvanger mag niet afhankelijk zijn van het formaat of de inhoud van `authorization_base`. De vorm en inhoud van de `authorization_base` is (nog) niet gebonden aan normatieve eisen. Het bepalen van vorm en inhoud doet GTK Verzender bij voorkeur in afstemming met de gebruikte infrastructuur.
