---
title: "Systeem identifiers autorisatie-servers"
uid: "TW-F-AU-002"
knooppunt: "Eis"
slug: "tw-f-au-002"
status: "Vervallen"
vereiste: "MOET"
omschrijving: "GTK Verzender en GTK Ontvanger MOETEN gebruik maken van dezelfde identifiers voor de systemen die opereren als autorisatie-servers (authorization server token endpoints)."
functie: ["Autorisatie"]
rol: ["GTK"]
actor: ["GTK Ontvanger", "GTK Verzender"]
toepassing: []
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Technisch"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-autorisatie.md"
opgenomen_in: ["pve-autorisatie", "pve-autorisatie-gtk", "z1-5-5-bgz-autorisatie-eisen", "z3-5-5-cor-autorisatie-eisen"]
referenties:
  - { titel: "Zie \\`aud\\`-velden bij Twiin 07 | Token request", link: "/afsprakenstelsel/10-6-2-1-twiin-07-token-request/" }
relaties: []
wijzigingssoort: "redactioneel"
opvolging: []
---
Het toekennen en gebruiken van identifiers van systemen is (nog) niet gebonden aan landelijke normatieve eisen. GTK Verzender en GTK Ontvanger moeten daarom onderling en in afstemming met de gebruikte infrastructuur afspraken maken over de te gebruiken identifiers van systemen. Voor nu is afgestemd dat de systeem identifiers zelf gekozen moeten zijn, maar de vorm van een FQDN of OID mogen hebben.
