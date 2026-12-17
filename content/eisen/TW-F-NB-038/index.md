---
title: "User Account Control"
uid: "TW-F-NB-038"
knooppunt: "Eis"
slug: "tw-f-nb-038"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Gebruikersaccounts MOETEN uitsluitend beschikken over de rechten die noodzakelijk zijn voor de uitvoering van hun werkzaamheden (least privilege). Reguliere gebruikersaccounts MOGEN geen beheerdersrechten hebben. Wijzigingen aan beveiligingskritische instellingen en onderdelen van het besturingssysteem MOETEN voorbehouden zijn aan expliciet geautoriseerde accounts of processen."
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
relaties:
  - { type: conform, doel: EXT-NEN7510-1, versie: "2024", toelichting: "Controls A.8.3" }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
* Windows: User Account Control (UAC) activeren, reguliere gebruikers geen lokale administratorrechten geven en afzonderlijke beheerdersaccounts gebruiken.

* Linux: Direct gebruik van het root-account beperken, beheertaken via sudo uitvoeren en reguliere gebruikers geen rootrechten geven.
* macOS: Standaardgebruikersaccounts toepassen, beheerdersrechten beperken en privilegeverhoging alleen toestaan wanneer noodzakelijk.
