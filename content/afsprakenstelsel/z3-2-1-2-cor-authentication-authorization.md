---
title: "Z3.2.1.2 | Cor: Authentication & Authorization"
slug_ta: "z3-2-1-2-cor-authentication-authorization"
weight: 227
parent: "z3-2-1-cor-tta-exchanging-correspondence-fhir-noti"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z3-cor-implementatiewijzer-correspondentie", "z3-2-cor-volume-1-twiin-technical-agreement", "z3-2-1-cor-tta-exchanging-correspondence-fhir-noti"]
prev: "z3-2-1-1-cor-data-interactions"
next: "z3-2-2-cor-correspondence-implementation"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z3-2-1-2-cor-authentication-authorization.md"
stelselversie: "2.0.0"
---
> [!NOTE]
>
> Original page can be found at: [10.4.2 \| TTA FHIR - Authorization](/afsprakenstelsel/10-4-2-tta-fhir-authorization/)
>

> [!INFO]
> Attention! The specifications and requirements in this chapter are still a specific implementation for the Notified Pull communication pattern and have not yet been generalized to work for other communication patterns.

## Resource server authorization: OAuth 2.0

On application level both the Notification endpoint of the Receiving System and the FHIR endpoint of Sending System are considered as resource endpoints that must be secured by <https://www.rfc-editor.org/rfc/rfc6749>. This implies that a client that wants to interact with a resource server (FHIR or Notification endpoint) must obtain an access token from an authorization server before it can interact with that resource server. The client must present this access token as bearer token in the HTTP Authorization header of each request to the resource server as specified in <https://www.rfc-editor.org/rfc/rfc6750#section-2.1>.

For further information on the transaction involved, please go to [10.6.2.1 \| Twiin-07 \| Token Request](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/)
