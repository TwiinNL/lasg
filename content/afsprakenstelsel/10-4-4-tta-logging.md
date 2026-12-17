---
title: "10.4.4 | TTA - Logging"
slug_ta: "10-4-4-tta-logging"
weight: 125
parent: "10-4-kern-volume-1b-technical-agreements-gf"
ancestors: ["10-technische-kern", "10-4-kern-volume-1b-technical-agreements-gf"]
prev: "pve-toestemming"
next: "pve-logging"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-4-4-tta-logging.md"
stelselversie: "2.0.0"
afspraak: "TW-AF-TA-002"
---
In the context of exchanging medical information, every component involved is required to keep a record of its actions. This process is called logging. The logging of actions follows two standards: NEN 7513 and IHE ATNA profile.

If a component is an Audit Record Repository (server), it must support all transactions. On the other hand, if a component sends logging (client), it can choose any transaction it wants to use.

[IHE ITI-20 \| Record Audit Event](/afsprakenstelsel/ihe-iti-20-record-audit-event/)

> [!INFO]
> Both the NEN 7513:2024 standard and the IHE ATNA profile only cover the logging of an access/data exchange events. The fact that, in an OAuth implementation, access tokens are first requested, issued, and possibly revoked is not explicitly addressed in these logging standards and profiles. Therefore, there does not appear to be any mandatory requirement to log such events. As a result, this may create a challenge later on when setting up monitoring and alerting for abuse patterns or unauthorized use.
