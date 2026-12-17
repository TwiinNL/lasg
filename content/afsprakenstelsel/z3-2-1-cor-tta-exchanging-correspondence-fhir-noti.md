---
title: "Z3.2.1 | Cor TTA Exchanging correspondence - FHIR Notified Pull"
slug_ta: "z3-2-1-cor-tta-exchanging-correspondence-fhir-noti"
weight: 225
parent: "z3-2-cor-volume-1-twiin-technical-agreement"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z3-cor-implementatiewijzer-correspondentie", "z3-2-cor-volume-1-twiin-technical-agreement"]
prev: "z3-2-cor-volume-1-twiin-technical-agreement"
next: "z3-2-1-1-cor-data-interactions"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z3-2-1-cor-tta-exchanging-correspondence-fhir-noti.md"
stelselversie: "2.0.0"
---
For this use-case the exchange pattern Notified Pull with FHIR is used. Below you will find the description of this exchange pattern.

> [!NOTE]
> Original page can be found at [10.3.1 \| TTA FHIR - Notified pull](/afsprakenstelsel/10-3-1-tta-fhir-notified-pull/)

This Twiin Technical Agreement (TTA) describes and specifies the technical responsibilities to which parties agree when connecting to exchange transactions to facilitate the Notified Pull. This TTA is based on the [TA Notified Pull](https://www.twiin.nl/tanp), with the normative specifications remaining unchanged. The informative specifications, however, have been described using a specific implementation.

The possibility to exchange a client's medical record is for example required in case of a patient referral or transfer. When different healthcare organizations are involved in a client's treatment plan, attention should be paid to the required legal permission and the possible 'burden' for the receiving system when a medical record is transferred.

## Relation to other documents

This document is written with the following documents as references:

* Nictiz - Informatiestandaard BgZ MSZ

* [TA Notified Pull v1.x.x (latest version)](https://www.twiin.nl/tanp)

## Format

The format of this section follows the main interactions as presented below in the simplified sequence diagram of the Notified Pull sequence.
![Scherm­afbeelding 2023-05-10 om 16.56.18.png](/images/ta200/3fd3304c-Scherm-afbeelding-2023-05-10-om-16.56.18.png)

Interaction numbers 1 and 3 are described in the [10.4.2 \| TTA FHIR - Authorization](/afsprakenstelsel/10-4-2-tta-fhir-authorization/). Interaction number 2 is described in[10.3.1.1 Notified Pull - Data interactions](/afsprakenstelsel/10-3-1-1-notified-pull-data-interactions/). A part of interaction number 4 is also described in [10.3.1.1 Notified Pull - Data interactions](/afsprakenstelsel/10-3-1-1-notified-pull-data-interactions/). For specifics of the context of the Notified Pull, see Nictiz information standards.

The sequence diagram below provides a complete overview that covers both the resource interactions and the authorization interactions of the complete Notified Pull interaction sequence.

The Twiin specific solutions for identification and addressing can be found in [10.4.2 \| TTA FHIR - Authorization](/afsprakenstelsel/10-4-2-tta-fhir-authorization/) and [10.4.5 \| TTA - Addressing](/afsprakenstelsel/10-4-5-tta-addressing/) respectively.

## Sequence diagram

The sequence diagram below visualizes the full flow for the Notified Pull interaction sequence, including both interactions in the data layer using HL7 FHIR (described in [10.3.1.1 Notified Pull - Data interactions](/afsprakenstelsel/10-3-1-1-notified-pull-data-interactions/)) and in authorization layer using OAuth 2.0 (marked cyan, described in [10.4.8 \| Network level security](/afsprakenstelsel/10-4-8-netwerk-level-security/)).

Each section consists of several steps. The steps correspond to the numbers in the sequence diagram.
![10.3.1 TTA Exchanging BgZ - FHIR Notified Pull (1).bmp](/images/ta200/1272c730-10.3.1-TTA-Exchanging-BgZ---FHIR-Notified-Pull-1).bmp)

| | | |
|---|---|---|
| **Section** | **Step** | **Description** |
| **Invite the Receiving Organization** | 1 | If the Notified Pull is part of a managed workflow involving both the Sending Organization and the Receiving Organization, and this workflow specifies the creation of a FHIR Task ('workflow task') at the Sending System, then the flow starts with the creation of this task on the Sending System. |
| **Invite the Receiving Organization** | 2 | The Sending System creates an authorization base, which is used later to communicate a presumed consent for the exchange of patient information. The Receiving System must treat the authorization base as an opaque element. The Receiving System should not depend on any information contained in the authorization base. |
| **Invite the Receiving Organization** | 3 | The Sending System creates one or two assertions, which can be used to request an access token in the next step. |
| **Invite the Receiving Organization** | 4-5 | The Sending System requests an access token which can be used in step 6. The Receiving System processes the token request and returns a token response containing, among other elements, an access token. The Sending System must treat the access token as opaque. The Sending System should not depend on any information contained in the access token. |
| **Invite the Receiving Organization** | 6-7 | By invoking a create interaction regarding a FHIR Task ('notification task') on the Receiving System, the Sending System invites the Receiving System to perform one or more Pull interactions. The Receiving System processes the invitation and sends a technical response to complete the create interaction. |
| **Notification about updated data by Sending Organization** | 8 | The Sending System repeats steps 3-5. |
| **Notification about updated data by Sending Organization** | 9-10 | The Sending System updates the notification task on the Receiving System using the create interaction. The Receiving System returns a technical response message. |
| **Cancellation by Sending Organization** | 11-12 | The 'cancellation by Sending Organization' option provides a means for the Sending System to cancel/revoke an erroneously created notification. Depending on the implementation at the Sending Organization, the Sending System might have to start the cancellation by revoking the authorization base created in step 2, by sending a revocation request to the Sending Organization's authorization server. The authorization server processes the request and returns a response. |
| **Cancellation by Sending Organization** | 13 | The Sending System repeats steps 3-5. |
| **Cancellation by Sending Organization** | 14-15 | The Sending Organization informs the Receiving Organization by updating the Notification Task on the Receiving System (Task.status is set to "cancelled"). The Receiving System returns a technical response message. |
| **Receiving Organization performs Pull interaction(s)** | 16 | The Receiving System creates one or two assertions, which can be used to request an access token in the next step. |
| **Receiving Organization performs Pull interaction(s)** | 17-19 | The Receiving System requests an access token which can be used to perform the intended Pull interactions. The Sending Organization's authorization server processes the token request and returns a token response containing (among others) an access token. Depending on the Sending System implementation, the Sending System can choose to verify the consent before issuing an access token (preferred option). The Receiving System must treat the access token as an opaque element. The Receiving System should not depend on any information contained in the access token. |
| **Receiving Organization performs Pull interaction(s)** | 20-23 | The Receiving System initiates the intended interactions and processes the responses. The Sending System verifies the access token and can additionally decide to verify the authorization base at this point in the flow. |
| **Receiving Organization performs Pull interaction(s)** | 24-27 | In case the notification task indicates that a workflow task is available that contains (additional) Pull interactions to be performed, the Receiving System obtains this workflow task from the Sending System. |
| **Receiving Organization performs Pull interaction(s)** | 28-31 | The Receiving System initiates the (additional) Pull interactions listed in the workflow task, and processes the responses. |
