---
title: "Exploit bescherming"
uid: "TW-F-NB-036"
knooppunt: "Eis"
slug: "tw-f-nb-036"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Systemen MOETEN voorzien zijn van beveiligingsmaatregelen die het misbruik van kwetsbaarheden in software (exploits) voorkomen, detecteren en beperken. Hiervoor MOETEN beschikbare en toepasbare exploitmitigatietechnieken worden ingeschakeld, passend bij het besturingssysteem, de systeemfunctie en het risicoprofiel."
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
* Windows: Data Execution Prevention (DEP), Address Space Layout Randomization (ASLR) en Microsoft Defender Exploit Protection.

* Linux: NX-bit (No-Execute), ASLR, stack canaries en aanvullende beveiligingsmaatregelen zoals SELinux of AppArmor.
* macOS: ASLR, Execute Disable (XD/NX), System Integrity Protection (SIP) en ingebouwde runtimebeveiliging.
