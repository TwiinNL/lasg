---
title: "Uitvoeren read-operatie uit workflow-task"
uid: "TW-P-NP-023"
knooppunt: "Eis"
slug: "tw-p-np-023"
status: "Normatief"
vereiste: "MOET"
omschrijving: "GTK Ontvanger MOET read-operaties uit de workflow-taak uit kunnen voeren op het resource-endpoint van GTK Verzender."
functie: []
rol: ["GTK"]
actor: ["GTK Ontvanger"]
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
  - { titel: "10.5.5 | Twiin-05 | Retrieve Resource(s)", link: "/afsprakenstelsel/10-5-5-twiin-05-retrieve-resource/" }
  - { titel: "10.3.1.1 Notified Pull - Data interactions", link: "/afsprakenstelsel/10-3-1-1-notified-pull-data-interactions/" }
relaties:
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
De read-operaties zijn opgenomen in de workflow-task onder `Task.input:read-available-resources`.
