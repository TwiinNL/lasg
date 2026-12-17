---
title: "Wachtwoordbeleid"
uid: "TW-F-NB-018"
knooppunt: "Eis"
slug: "tw-f-nb-018"
status: "Normatief"
vereiste: "ZOU MOETEN"
omschrijving: "Een GTK ZOU password policies MOETEN hebben voor complexiteit, uniciteit en geldigheidsduur."
functie: ["Netwerkbeveiliging"]
rol: ["GTK Leverancier"]
actor: []
toepassing: ["BgZ Correspondentie"]
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Zelfverklaring"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-netwerkbeveiliging.md"
opgenomen_in: ["eisen-netwerkbeveiliging", "pve-netwerkbeveiliging", "z1-5-10-bgz-netwerkbeveiligingseisen", "z3-5-10-cor-netwerkbeveiligingseisen"]
relaties:
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Het wachtwoordbeleid ZOU de volgende eisen MOETEN bevatten:

* Minimale passwordlengte voor accounts: 12+ characters
* Passwordcomplexiteit vereist
* Password mag niet eerder gebruikt zijn
* Account wordt vergrendeld na 5 verkeerde inlogpogingen
* Account kan alleen handmatig weer worden vrijgegeven
* Maximale geldigheidsduur van een password is 90 dagen
* Check op gelekte wachtwoorden.
