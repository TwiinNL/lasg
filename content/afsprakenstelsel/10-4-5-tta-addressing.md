---
title: "10.4.5 | TTA - Addressing"
slug_ta: "10-4-5-tta-addressing"
weight: 127
parent: "10-4-kern-volume-1b-technical-agreements-gf"
ancestors: ["10-technische-kern", "10-4-kern-volume-1b-technical-agreements-gf"]
prev: "pve-logging"
next: "pve-adressering"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-4-5-tta-addressing.md"
stelselversie: "2.0.0"
---
To communicate between GTK's, the technical endpoints must be known. In the addressing functionality ZORG-AB technical endpoints of all Twiin Participants and their GTK's are published. These endpoints are registered and kept up tot date in ZORG-AB by the Twiin governance. In this way Twiin makes reliable addressing information public to all GTK's. However, the use of ZORG-AB is not requirement, and alternate means of obtaining addressing information is permitted. It is not mandatory to use the ZORG-AB interfaces, it is mandatory for the GTK management organisations to inform Twiin about (changes in) the addressing information.

To search for GTK endpoints with ZORG-AB, you can use the Get_Organization and Get_Endpoint transactions.

When additional internal routing is necessary, the Twiin Participant in question is responsible for making relevant routing information available to other participants.

This information may be retrieved by other participants using the applicable Twiin transactions for routing information retrieval, such as:

* Get HealthcareService (to determine the appropriate internal service or organisational context)

* Get ActivityDefinition / PlanDefinition (to determine the expected action or workflow step)

These transactions enable the requesting party to obtain sufficient information to correctly populate and direct the notification or workflow Task.
