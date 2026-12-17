---
title: "ICT-gereedheid voor bedrijfscontinuïteit"
uid: "TW-F-NB-002"
knooppunt: "Eis"
slug: "tw-f-nb-002"
status: "Normatief"
vereiste: "MOET"
omschrijving: "De Twiin Deelnemer MOET ICT-gereedheid voor bedrijfscontinuïteit hebben geborgd."
functie: ["Netwerkbeveiliging"]
rol: ["Twiin Deelnemer"]
actor: []
toepassing: ["BgZ Correspondentie"]
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Externe verklaring"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-netwerkbeveiliging.md"
opgenomen_in: ["pve-netwerkbeveiliging", "pve-netwerkbeveiliging-twiin-deelnemer", "z1-5-10-bgz-netwerkbeveiligingseisen", "z3-5-10-cor-netwerkbeveiligingseisen"]
relaties:
  - { type: conform, doel: EXT-NEN7510-1, versie: "2024", toelichting: "Controls A.5.30" }
  - { type: vervangt, doel: TW-F-NB-004, toelichting: "PoC-aanname: de exitstrategie (004, vervallen) is opgenomen in de toelichting van 002." }
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
De Twiin Deelnemer ZOU een exitstrategie MOETEN opstellen om over te stappen naar een andere GTK Leverancier waarbij rekening gehouden is met:

* Een opzegtermijn die voldoende is om te migreren
* Logging, data en configuratiegegevens worden pas verwijderd na succesvolle migratie
* Een onafhankelijke partij controleert of alle data succesvol gemigreerd is Daarnaast ZOU een Twiin Deelnemer een Disaster recovery plan MOETEN opstellen waarin is vastgelegd:
* Welke partijen zijn essentieel voor de bedrijfsvoering
* Alternatieven voor leveranciers en distributiekanalen
* Communicatiekanalen naar Twiin Deelnemers
* Stappenplan voor herstel.
