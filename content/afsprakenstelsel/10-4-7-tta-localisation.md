---
title: "10.4.7 | TTA - Localisation"
slug_ta: "10-4-7-tta-localisation"
weight: 123
parent: "10-4-kern-volume-1b-technical-agreements-gf"
ancestors: ["10-technische-kern", "10-4-kern-volume-1b-technical-agreements-gf"]
prev: "pve-routing"
next: "10-4-8-netwerk-level-security"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-4-7-tta-localisation.md"
stelselversie: "2.0.0"
---
Localisation is searching the sources that (might) have relevant information on the client. Localisation on a broad level is done via an interface [Mitz](https://vzvz.atlassian.net/wiki/spaces/MA11/pages/829655816/Koppelvlakken)offers. This means the GTK should offer Mitz Connector functionality when an explicit patient consent is necessary for the information exchange the GTK supports.

With the so-called [open authorization query](https://www.mitz-toestemming.nl/sites/default/files/2022-05/VZVZ_Mitz_Implementatiehandleiding_OpenGesloten_v3.8.0.pdf) a healthcare provider can ask Mitz which other healthcare providers maintain records of a certain client may and can be consulted for one or more data categories. The result gives 0 or more healthcare providers (identified with URA) that have client consent to share the requested datatype and *might* have it. The URA-identifier in combination with the type of electronic service(s) that need to be addressed can be used as search parameter to find corresponding Twiin GTK interfaces in ZORG-AB (see [addressing](/afsprakenstelsel/10-4-5-tta-addressing/)).
