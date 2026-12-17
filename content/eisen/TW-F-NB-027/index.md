---
title: "Beperk verdacht gedrag van software"
uid: "TW-F-NB-027"
knooppunt: "Eis"
slug: "tw-f-nb-027"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Systemen MOETEN voorzien zijn van beveiligingsmaatregelen die het aanvalsoppervlak beperken en potentieel schadelijk gedrag van applicaties en processen voorkomen of blokkeren. Deze maatregelen MOETEN passend zijn bij het besturingssysteem, de systeemfunctie en het risicoprofiel."
functie: ["Netwerkbeveiliging"]
rol: ["GTK"]
actor: []
toepassing: ["BgZ Correspondentie"]
implicatie: "Voorbeelden van maatregelen"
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
Aanvullende implementatierichtlijn

* Windows Server: Microsoft Defender ASR-rules activeren, afgestemd op de serverfunctie.
* Linux: SELinux of AppArmor, beperking van uitvoerbare processen en applicatie-whitelisting waar mogelijk.
* macOS: Gatekeeper, System Integrity Protection (SIP) en applicatiebeperkingen.
