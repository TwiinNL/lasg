---
title: "Opzoekbaar maken publieke sleutel gebruikt voor ondertekening"
uid: "TW-F-IA-003"
knooppunt: "Eis"
slug: "tw-f-ia-003"
status: "Normatief"
vereiste: "MOET"
omschrijving: "GTK Verzender en GTK Ontvanger MOETEN de publieke sleutel(s) die zij gebruiken voor de ondertekening van JWT's via `kid` opzoekbaar maken voor elkaar."
functie: ["Identificatie", "Authenticatie"]
rol: ["GTK"]
actor: ["GTK Ontvanger", "GTK Verzender"]
toepassing: []
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Technisch"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-identificatie-en-authenticatie.md"
opgenomen_in: ["pve-identificatie-en-authenticatie", "pve-identificatie-en-authenticatie-gtk", "z1-5-4-bgz-identificatie-en-authenticatie-eisen", "z3-5-4-cor-identificatie-en-authenticatie-eisen"]
referenties:
  - { titel: "10.4.2 | TTA FHIR - Authorization", link: "/afsprakenstelsel/10-4-2-tta-fhir-authorization/" }
relaties: []
wijzigingssoort: "redactioneel"
opvolging: []
---
De wijze waarop de uitwisseling van publieke sleutels tussen GTK Verzender en GTK Ontvanger plaatsvindt is (nog) niet gebonden aan normatieve eisen. Het is aan GTK Verzender en GTK Ontvanger AANBEVOLEN om onderling en in afstemming met de gebruikte infrastructuur afspraken te maken over de wijze van uitwisseling van publieke sleutels.
