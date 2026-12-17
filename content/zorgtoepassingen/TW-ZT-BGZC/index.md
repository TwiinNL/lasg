---
title: "BgZ Correspondentie"
uid: "TW-ZT-BGZC"
knooppunt: "Zorgtoepassing"
slug: "tw-zt-bgzc"
samenvatting: "Zorgtoepassing voor het uitwisselen van de Basisgegevensset Zorg (BgZ) in de correspondentie tussen zorgaanbieders."
status: "Normatief"
versie: "2.0.0"
ingang_stelselversie: "2.0.0"
domein: ["MSZ", "VVT", "HA"]
patroon: ["Notified Pull"]
beheerder: ["Twiin"]
relaties:
  - { type: vereist, doel: TW-LA-TA-001, versie: "1.0", toelichting: "PoC-demo: pint 1.0 terwijl de LA op 1.01 staat." }
  - { type: vereist, doel: TW-AF-TA-002, versie: "2.0.0", toelichting: "PoC-demo: afhankelijk van een generieke afspraak zonder LA-label." }
  - { type: conform, doel: EXT-BGZ, versie: "2017" }
wijzigingssoort: "redactioneel"
opvolging: []
---

Zie de [implementatiewijzer BgZ](/afsprakenstelsel/z1-bgz-implementatiewijzer-basisgegevensset-zorg/). De zorgtoepassing bouwt voort op het generieke deel van het Twiin Afsprakenstelsel. Alle eisen
met `geldt_voor: TW-ZT-BGZC` verschijnen automatisch hieronder; de landelijke afspraken en
afspraken waarvan de toepassing afhankelijk is, staan bij *Relaties en afhankelijkheden*.
