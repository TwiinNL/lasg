---
title: "Onnodige software"
uid: "TW-F-NB-029"
knooppunt: "Eis"
slug: "tw-f-nb-029"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Er MOET beleid zijn waar mee men software of functies identificeert die niet langer nodig zijn of die misbruikt kunnen worden, en ervoor zorgt dat ze worden verwijderd of correct worden uitgeschakeld."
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
Door mogelijk kwetsbare software, functies of diensten uit te schakelen of te verwijderen wordt het aanvalsoppervlak te verkleind en misbruik door aanvallers te voorkomen. Deze mitigerende maatregel MAG worden geïmplementeerd via de volgende stappen:

* Verwijder verouderde (legacy) software. Schakel oudere versies van software uit of verwijder ze wanneer ze geen updates of beveiligingspatches meer ontvangen.
* Schakel ongebruikte functies uit. Zet onnodige besturingssysteemfuncties uit, zoals SMBv1, Telnet of RDP, als deze niet vereist zijn.
* Beheer applicaties die door gebruikers worden geïnstalleerd. Voorkom dat gebruikers niet-geautoriseerde software installeren via groepsbeleid of andere beheertools.
