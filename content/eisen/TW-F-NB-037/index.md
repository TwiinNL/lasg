---
title: "Update software"
uid: "TW-F-NB-037"
knooppunt: "Eis"
slug: "tw-f-nb-037"
status: "Normatief"
vereiste: "MOET"
omschrijving: "Systemen MOETEN tijdig worden bijgewerkt om bescherming te bieden tegen bekende kwetsbaarheden door het toepassen van patches en updates die door leveranciers worden uitgebracht."
functie: ["Netwerkbeveiliging"]
rol: ["GTK"]
actor: []
toepassing: ["BgZ Correspondentie"]
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Externe verklaring"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-netwerkbeveiliging.md"
opgenomen_in: ["eisen-netwerkbeveiliging", "pve-netwerkbeveiliging", "z1-5-10-bgz-netwerkbeveiligingseisen", "z3-5-10-cor-netwerkbeveiligingseisen"]
relaties:
  - { type: conform, doel: EXT-NEN7510-1, versie: "2024", toelichting: "Controls A.8.19" }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Regelmatige updates verminderen het aanvalsoppervlak en voorkomen dat aanvallers misbruik maken van bekende beveiligingslekken. Dit geldt voor besturingssystemen, applicaties, stuurprogramma's (drivers) en firmware. Het patchbeleid ZOU ten minste de volgende eisen MOETEN bevatten:

* Security Updates worden maandelijks geïnstalleerd
* Kritieke security updates (CVSS ≥ 8,0) worden binnen 72 uur geïnstalleerd.
