---
title: "Accountbeleid"
uid: "TW-F-NB-024"
knooppunt: "Eis"
slug: "tw-f-nb-024"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Er MOET beleid voor accountgebruik zijn dat helpt ongeautoriseerde toegang te beperken door regels te configureren en af te dwingen die bepalen hoe en wanneer accounts gebruikt mogen worden. Deze beleidsregels omvatten onder andere het afdwingen van accountvergrendeling, het beperken van inlogtijden en het instellen van time-outs bij inactiviteit."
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
Een correcte configuratie van deze regels vermindert het risico op brute-force aanvallen, diefstal van inloggegevens en ongeautoriseerde toegang, doordat de mogelijkheden voor kwaadwillenden om accounts te misbruiken worden beperkt. Deze mitigatie ZOU MOETEN worden geïmplementeerd via o.a. de volgende maatregelen:

* Accountvergrendelingsbeleid waarmee na een bepaald aantal mislukte inlogpogingen (bijv. 3--5 pogingen) het account voor een bepaalde periode wordt vergrendeld (bijv. 15 minuten) of pas na ontgrendeling door een beheerder weer toegankelijk is.  
* Time-out bij inactiviteit en sessiebeëindiging: Sessies verlopen na een bepaalde tijd (b.v. 15 minuten)  
* Beleid voor wachtwoordverloop: Dwing regels af waarbij gebruikers hun wachtwoord na een bepaalde periode moeten wijzigen (bijv. elke 90 dagen) en voorkom hergebruik van oude wachtwoorden via wachtwoordgeschiedenis.  
* Accountverval en deactivering: Configureer gebruikersaccounts, vooral voor tijdelijke medewerkers of contractanten, zodat ze automatisch verlopen na een bepaalde datum of gebeurtenis (uitdiensttreding). Accounts die gedurende een bepaalde periode niet worden gebruikt, moeten automatisch worden gedeactiveerd.  
* Sessies verlopen na een bepaalde tijd (b.v. 15 minuten)
* Accounts worden meteen disabled na uitdiensttreding
* Accounts worden na 30 dagen inactiviteit geblokkeerd.
