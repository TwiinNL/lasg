---
title: "Beveiligingskritische systeemconfiguratie"
uid: "TW-F-NB-016"
knooppunt: "Eis"
slug: "tw-f-nb-016"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Beveiligingskritische systeemconfiguraties MOETEN worden beschermd tegen ongeautoriseerde wijzigingen. Systemen MOETEN hiervoor ten minste de volgende maatregelen toepassen:\n\n* Toegang tot en wijziging van beveiligingskritische systeemconfiguraties MOET worden beperkt tot expliciet geautoriseerde gebruikers en processen.\n* Configuratie-instellingen en toegangsrechten MOETEN centraal of aantoonbaar beheerst worden afgedwongen.\n* Wijzigingen in beveiligingskritische systeemconfiguraties MOETEN worden gelogd en gemonitord, zodat ongeautoriseerde wijzigingen kunnen worden gedetecteerd."
functie: ["Netwerkbeveiliging"]
rol: ["GTK"]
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
* Windows: Registerpermissies afdwingen via Group Policy; gevoelige registersleutels monitoren via Windows Event Log of SIEM.

* Linux: Bestandsrechten op configuratiebestanden afdwingen; wijzigingen monitoren via auditd of een SIEM.
* macOS: Configuratiebeleid afdwingen via MDM; wijzigingen monitoren via systeemlogging en geschikte beveiligingstooling.
