---
title: "Z1.2 | BgZ Volume 1 - Twiin Technical Agreement"
slug_ta: "z1-2-bgz-volume-1-twiin-technical-agreement"
weight: 189
parent: "z1-bgz-implementatiewijzer-basisgegevensset-zorg"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg"]
prev: "z1-1-2-opvraging-bgz-bij-eerdere-behandelaar"
next: "z1-2-1-tta-exchanging-bgz-fhir-notified-pull"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-2-bgz-volume-1-twiin-technical-agreement.md"
stelselversie: "2.0.0"
---
This volume describes the technical side of the agreements to exchange information described in the Dutch standard Basisgegevensset Zorg. This technical agreement provides the exchange patterns in which this standard will be transmitted between two Twiin participants. In both patterns the consulting party should only query the data that is necessary.

## Pushing the information

Because of the potential size of and potential security issues with the dataset BgZ, a traditional push was not preferred. The Notified Pull exchange pattern provides more possibilities surrounding these potential problems, like data minimisation by only querying the data that is needed and using user authentication on privacy data.

## Pulling the information

Due to the nature of the dataset, the natural pull is the exchange pattern direct pull. There is only one dataset in each datasource, which means there is no need for further indexing. Localising the datasources is enough to find the dataset.

{{< child-pages >}}
