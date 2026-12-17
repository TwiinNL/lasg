---
title: "Identifiers GTK"
uid: "TW-F-IA-005"
knooppunt: "Eis"
slug: "tw-f-ia-005"
status: "Normatief"
vereiste: "MOET"
omschrijving: "GTK Verzender en GTK Ontvanger MOETEN gebruik maken van dezelfde identifiers voor de systemen die opereren als autorisatie-servers (authorization server token endpoints)"
functie: ["Authenticatie"]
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
  - { titel: "Zie \\`aud\\`-velden in Twiin-07 | Token Request", link: "/afsprakenstelsel/10-6-2-1-twiin-07-token-request/" }
relaties: []
wijzigingssoort: "redactioneel"
opvolging: []
---
Het toekennen en gebruiken van identifiers van systemen is (nog) niet gebonden aan landelijke normatieve eisen. GTK Verzender en GTK Ontvanger MOETEN daarom onderling en in afstemming met de gebruikte infrastructuur afspraken maken over de te gebruiken identifiers van systemen. Voor nu is afgestemd dat de systeem identifiers zelf gekozen moeten zijn, maar de vorm van een FQDN of OID mogen hebben.
