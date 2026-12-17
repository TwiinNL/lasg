---
title: "Netwerkbeveiliging (mTLS 1.3)"
uid: "TW-LA-TA-001"
knooppunt: "LA"
soort: "TA"
vorm: "samengesteld"
slug: "tw-la-ta-001"
samenvatting: "Landelijke afspraak over beveiliging op netwerkniveau: TLS 1.3 met wederzijdse authenticatie (mTLS) op basis van PKIoverheid-certificaten, inclusief CRL/OCSP-controle en DNSSEC."
permalink: ""
status: "Draft"
versie: "1.01"
ingangsdatum: "2026-05-28"
ingang_stelselversie: "1.5"
vervaldatum: ""
vervaldatum_stelselversie: ""
domein: ["MSZ", "VVT", "HA"]
uitwisseling: ["Verwijzing", "Overdracht"]
patroon: ["Notified Pull", "Pull", "Indexed Pull", "Push"]
functie: ["Netwerkbeveiliging", "Authenticatie", "Identificatie"]
voorwaarden: "Geldt voor alle systeem-tot-systeem-verbindingen binnen het stelsel, ongeacht het communicatiepatroon."
conformiteitscriteria: "Verbindingen gebruiken uitsluitend TLS 1.3 met wederzijdse authenticatie (mTLS). Systemen die de geldigheid van het PKIoverheid-servercertificaat van andere systemen controleren, MOETEN dit volgens de meest recent gepubliceerde CRL of via OCSP minimaal ieder uur doen."
auteur: ["Working Group TA"]
autorisator:
  - naam: "VWS programma LDN"
    datum: "-"
beheerder: ["Twiin"]
relaties:
  - { type: bestaat_uit, doel: TW-AF-GF-001, versie: "2.0.0" }
  - { type: bestaat_uit, doel: TW-AF-TA-001, versie: "2.0.0" }
  - { type: bestaat_uit, doel: TW-EB-NB-DNSSEC, versie: "1.0" }
  - { type: conform, doel: EXT-RFC8705 }
  - { type: conform, doel: EXT-NCSC-TLS, versie: "2025-05" }
  - { type: conform, doel: EXT-PKIO-CPS, versie: "5.4" }
toepassingen: ["MedMij", "AORTA", "NUTS"]
wijzigingslog:
  - datum: "2026-12-16"
    versie: "1.01"
    wijziging: "PoC: omgezet naar samengestelde landelijke afspraak (onderdelen als losse knooppunten)."
  - datum: "2026-12-07"
    versie: "1.01"
    wijziging: "Correctie bij herpublicatie ontwikkelsupplement"
  - datum: "2026-04-09"
    versie: "1.0"
    wijziging: "Vastgesteld bij Stelselversie 1.5 (TLS 1.3 verplicht)."
wijzigingssoort: "redactioneel"
opvolging: []
uitgelicht: true
prioriteit: 1
---

Deze landelijke afspraak legt de beveiliging van het transportkanaal tussen systemen vast.
Alle systeem-tot-systeem-verbindingen binnen het stelsel verlopen via wederzijds
geauthenticeerde TLS 1.3 (mTLS) met servercertificaten uit het PKIoverheid-stelsel.

De afspraak is **samengesteld**: de generieke functie, de technische afspraak en de
DNSSEC-eisenbundel zijn zelfstandige knooppunten met een eigen versie. Deze LA pint de
versies van haar onderdelen; wijzigt een onderdeel inhoudelijk, dan is een herziening
van deze LA (en dus vaststelling) nodig.
