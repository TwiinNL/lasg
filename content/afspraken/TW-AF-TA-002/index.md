---
title: "TTA – Logging"
uid: "TW-AF-TA-002"
knooppunt: "Afspraak"
soort_afspraak: "TA"
slug: "tw-af-ta-002"
samenvatting: "Elke betrokken component logt zijn acties volgens NEN 7513 en het IHE ATNA-profiel."
status: "Normatief"
reikwijdte: "generiek"
versie: "2.0.0"
ingang_stelselversie: "2.0.0"
functie: ["Logging"]
beheerder: ["Twiin"]
auteur: ["Working Group TA"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-4-4-tta-logging.md"
relaties:
  - { type: bestaat_uit, doel: TW-F-NB-033 }
  - { type: conform, doel: EXT-NEN7513, versie: "2024" }
  - { type: conform, doel: EXT-IHE-ATNA }
wijzigingssoort: "redactioneel"
opvolging: []
---

In the context of exchanging medical information, every component involved is required to keep a record of its actions. This process is called logging. The logging of actions follows two standards: NEN 7513 and IHE ATNA profile.

If a component is an Audit Record Repository (server), it must support all transactions. On the other hand, if a component sends logging (client), it can choose any transaction it wants to use.

Both the NEN 7513:2024 standard and the IHE ATNA profile only cover the logging of an access/data exchange events. The fact that, in an OAuth implementation, access tokens are first requested, issued, and possibly revoked is not explicitly addressed in these logging standards and profiles. Therefore, there does not appear to be any mandatory requirement to log such events. As a result, this may create a challenge later on when setting up monitoring and alerting for abuse patterns or unauthorized use.

> **PoC-demo:** deze afspraak is *generiek* maar (nog) geen onderdeel van een landelijke afspraak. Het impact-dashboard signaleert dat.
