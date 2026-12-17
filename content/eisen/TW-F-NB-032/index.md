---
title: "Veilig opstarten systemen"
uid: "TW-F-NB-032"
knooppunt: "Eis"
slug: "tw-f-nb-032"
status: "Normatief"
vereiste: "ZOU MOETEN"
omschrijving: "Systemen ZOUDEN zodanig MOETEN worden geconfigureerd en beheerd dat de integriteit van het opstartproces wordt gewaarborgd. Vanuit een dergelijk beleid ZOU de volledige opstartketen - inclusief firmware, bootloader, besturingssysteem en kritieke systeemcomponenten - MOETEN worden beschermd tegen ongeautoriseerde wijzigingen. Deze eis is van toepassing bij zowel fysieke systemen als gevirtualiseerde omgevingen (zoals virtual machines, hypervisors en cloud-infrastructuren) indien de partijen hier zelf controle over hebben."
functie: ["Netwerkbeveiliging"]
rol: ["GTK Beheerder", "GTK"]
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
Het doel is het voorkomen van manipulatie tijdens het opstartproces door aanvallers die persistentie proberen te verkrijgen via firmware-, bootloader- of OS-aanpassingen. Deze mitigatie kan worden geïmplementeerd via o.a. de volgende maatregelen:

* Secure Boot afdwingen;
* Gebruik van Trusted Platform Modules (TPM);
* Toepassen van Bootloader Paswoorden;
* Runtime integriteitscontrole van kritieke bestanden en processen.
