---
title: "Uitvoeren read-operatie ophalen workflow-task"
uid: "TW-P-NP-021"
knooppunt: "Eis"
slug: "tw-p-np-021"
status: "Normatief"
vereiste: "MOET"
omschrijving: "De GTK Ontvanger MOET een read-operatie voor het ophalen van de Workflow-task uit kunnen voeren op het resource-endpoint van GTK Verzender."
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
  - { titel: "10.5.3 | Twiin-03 | Get Workflow Task", link: "/afsprakenstelsel/10-5-3-twiin-03-get-workflow-task/" }
  - { titel: "10.3.1.1 Notified Pull - Data interactions", link: "/afsprakenstelsel/10-3-1-1-notified-pull-data-interactions/" }
relaties:
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
De indicator voor de aanwezigheid van een workflow-task is opgenomen in de notificatie-task onder Task.input:get-workflow-task.valueBoolean (waarde is `true`).
