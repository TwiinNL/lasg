---
title: "Aanmaken access token request voor resource endpoint"
uid: "TW-F-AU-003"
knooppunt: "Eis"
slug: "tw-f-au-003"
status: "Normatief"
vereiste: "MOET"
omschrijving: "De GTK Ontvanger MOET conform de specificaties een access token request voor toegang tot het resource-endpoint aan kunnen maken en aan GTK Verzender versturen."
functie: ["Autorisatie"]
rol: ["GTK"]
actor: ["GTK Ontvanger"]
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
  - { titel: "10.6.2.1 | Twiin-07 | Token Request | Access token request", link: "/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#access-token-request" }
  - { titel: "10.6.2.1 | Twiin-07 | Token Request | Authorization grant", link: "/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-grant" }
  - { titel: "10.6.2.1 | Twiin-07 | Token Request | Authorization base", link: "/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-base" }
relaties: []
wijzigingssoort: "redactioneel"
opvolging: []
---
Eventueel inclusief een eerder van GTK Verzender ontvangen `authorization_grant`, welke de digitale representatie van de veronderstelde toestemming (`authorization_base`) bevat.
