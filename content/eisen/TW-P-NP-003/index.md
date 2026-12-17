---
title: "Aanbieden token-endpoint"
uid: "TW-P-NP-003"
knooppunt: "Eis"
slug: "tw-p-np-003"
status: "Normatief"
vereiste: "MOET"
omschrijving: "De GTK Verzender en de GTK Ontvanger MOETEN een token-endpoint aan elkaar aanbieden."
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
  - { titel: "10.3.1 | TTA FHIR - Notified pull", link: "/afsprakenstelsel/10-3-1-tta-fhir-notified-pull/" }
relaties:
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Een endpoint kan worden gedeeld door meerdere Twiin Deelnemers (bijv. een endpoint per GTK/ SaaS-dienst) of er kan sprake zijn van een endpoint per Twiin Deelnemer.
