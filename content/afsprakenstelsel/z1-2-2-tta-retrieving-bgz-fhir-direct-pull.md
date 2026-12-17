---
title: "Z1.2.2 | TTA Retrieving BgZ - FHIR Direct Pull (Informative)"
slug_ta: "z1-2-2-tta-retrieving-bgz-fhir-direct-pull"
weight: 194
parent: "z1-2-bgz-volume-1-twiin-technical-agreement"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-2-bgz-volume-1-twiin-technical-agreement"]
prev: "z1-2-1-3-bgz-routing"
next: "z1-2-3-tta-retrieving-bgz-soap-indexed-pull"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-2-2-tta-retrieving-bgz-fhir-direct-pull.md"
stelselversie: "2.0.0"
---
> [!WARNING]
>
> Informative only. Please contact [info@twiin.nl](mailto:info@twiin.nl) if you are implementing this exchange pattern.

For this use case the exchange pattern Direct Pull with FHIR is used. Below you will find the description of this exchange pattern.

> [!NOTE]
> Original page can be found at: [10.3.4 \| TTA FHIR - Pull (Draft)](https://vzvz.atlassian.net/wiki/spaces/Twiin/pages/123240787/10.3.4+TTA+FHIR+-+Pull+Draft)

> [!WARNING]
> This exchange pattern (Direct Pull) is Draft, intended for further coordination with suppliers and healthcare providers.

This Twiin Technical Agreement (TTA) describes and specifies technical responsibilities to which parties agree when connecting to exchange transactions to facilitate the Direct Pull.

The retrieval of a patient's medical record might for instance be initiated to retrieve history when the patient is scheduled for a patient requested second opinion. This transaction will only be supported with explicit consent of the patient.

## Sequence diagram

The sequence diagram below visualises the flow for the Direct Pull interaction sequence based on HL7 FHIR®.

![image-20240425-115024.png](/images/ta200/df094ea4-image-20240425-115024.png)

The section consists of two steps. The steps correspond to the numbers in the sequence diagram.

| | | |
|---|---|---|
| **Retrieving Organization performs Pull interaction(s)** | 1-2 | The Retrieving System executes the necessary FHIR queries to retrieve the necessary information for the use case. See [10.5.4 \| Twiin-04 \| Search Resource(s)](/afsprakenstelsel/10-5-4-twiin-04-search-resource/) for a detailed description for the retrieval of resources. |
