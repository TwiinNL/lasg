---
title: "10.6.5 | Addressing - ZORG-AB Transacties"
slug_ta: "10-6-5-addressering-zorg-ab-transacties"
weight: 162
parent: "10-6-kern-volume-2b-transactions-gf"
ancestors: ["10-technische-kern", "10-6-kern-volume-2b-transactions-gf"]
prev: "ihe-iti-82-retrieve-syslog-event"
next: "10-6-6-routing"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-6-5-addressering-zorg-ab-transacties.md"
stelselversie: "2.0.0"
---
Beschreven in de "VZVZ ZORG-AB Implementatiehandleiding".

> [!NOTE]
> Dit is een externe transactie. Zie voor meer informatie: <https://www.vzvz.nl/diensten/gemeenschappelijke-diensten/zorg-ab/implementeren-leveranciers>

Binnen Twiin worden de volgende transacties gebruikt:

* GET Organization

* GET Endpoint

[ZORG-AB](https://www.vzvz.nl/diensten/gemeenschappelijke-diensten/zorg-ab/releases) kent twee type interfaces die gebruikt kunnen worden: Native REST (OData URL conventies) en een HL7 FHIR interface. De GTK kan kiezen of, en zo ja welke interface van ZORG-AB gebruikt wordt. ZORG-AB dient nog wel aangepast te worden om ook Twiin Electronic Services te kunnen registreren. Hiervoor komt dan ook een zoekparameter, maar een gebruiker zou ook alle elektronische diensten van een bepaalde zorgaanbieder kunnen opvragen en daaruit een passende dienst kiezen (bijv die binnen het eigen domein).

Twiin publiceert de GTK-informatie in ZORG-AB. Het gebruik van de ZORG-AB transacties door een GTK is niet verplicht.
