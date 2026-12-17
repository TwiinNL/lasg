---
title: "Z3.2.1.1 | Cor - Data interactions"
slug_ta: "z3-2-1-1-cor-data-interactions"
weight: 226
parent: "z3-2-1-cor-tta-exchanging-correspondence-fhir-noti"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z3-cor-implementatiewijzer-correspondentie", "z3-2-cor-volume-1-twiin-technical-agreement", "z3-2-1-cor-tta-exchanging-correspondence-fhir-noti"]
prev: "z3-2-1-cor-tta-exchanging-correspondence-fhir-noti"
next: "z3-2-1-2-cor-authentication-authorization"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z3-2-1-1-cor-data-interactions.md"
stelselversie: "2.0.0"
---
> [!NOTE]
>
> Original page can be found at: [10.3.1.1 Notified Pull - Data interactions](/afsprakenstelsel/10-3-1-1-notified-pull-data-interactions/)

This chapter describes all relevant interactions for the Notified Pull interaction sequence on data level.

## Notified Pull interaction sequence

All relevant interactions for the Notified Pull interaction sequence on data level are displayed in the sequence diagram below.
![10.3.1.1 Notified Pull - Data interactions.bmp](/images/ta200/17221069-10.3.1.1-Notified-Pull---Data-interactions.bmp)

Description of the interactions in this sequence diagram:

| | |
|---|---|
| **Steps** | **Description** |
| 1 | If the Notified Pull is part of a managed workflow involving both the Sending Organization and the Receiving Organization, and this workflow specifies the creation of a FHIR 'workflow task' at the sending system, then the flow starts with a creation of this task on the sending system. See [Notification Task vs Workflow Task](/afsprakenstelsel/10-3-1-1-notified-pull-data-interactions/#notification-task-vs-workflow-task) for additional details. |
| 2-3 | The sending system invites the receiving system to perform one or more Pull interactions (FHIR requests) by sending a FHIR task resource ('notification task') to the receiving system using a FHIR create interaction. The receiving system processes the invitation and sends a technical response to complete the create interaction. See [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) for a detailed description. |
| 4-5 | When the data set for which a notification message has been sent is updated in the sending system, the sending system must inform the receiving system about this update by sending a new notification message. The receiving system processes the invitation and sends a technical response to complete the create interaction. See [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) for a detailed description. |
| 6-7 | The 'cancellation by Sending Organization' option provides a means for the sending system to cancel or revoke an erroneously created notification. The sending system communicates the cancellation to the receiving system by sending an updated notification task to the receiving system using a FHIR conditional update interaction. The receiving system processes the interaction and sends a technical response to complete the conditional update interaction. See [10.5.2 \| Twiin-02 \| Cancel Notification Task](/afsprakenstelsel/10-5-2-twiin-02-cancel-notification-task/) for a detailed description. |
| 8-9 | The receiving system extracts the intended FHIR requests from the notification task listed in Task.input:read-available-resource and Task.input:query-available-resources. Subsequently, the receiving system initiates these FHIR requests and processes the responses. See [10.5.5 \| Twiin-05 \| Retrieve Resource(s)](/afsprakenstelsel/10-5-5-twiin-05-retrieve-resource/) for a detailed description for the retrieval of resources referenced in Task.input:read-available-resources. See [10.5.4 \| Twiin-04 \| Search Resource(s)](/afsprakenstelsel/10-5-4-twiin-04-search-resource/) for a detailed description for the retrieval of resources referenced in Task.input:query-available-resources. |
| 10-11 | In case that the notification task contains an indication that there is a workflow task at the sending system that contains additional FHIR requests (i.e. when Task.input:get-worflow-task.valueBoolean is true), the receiving system requests the workflow task at the sending system. See [10.5.3 \| Twiin-03 \| Get Workflow Task](/afsprakenstelsel/10-5-3-twiin-03-get-workflow-task/) |
| 12-13 | The receiving system extracts the intended FHIR requests from the workflow task. Subsequently, the receiving system initiates these FHIR requests and processes the responses. See [10.5.5 \| Twiin-05 \| Retrieve Resource(s)](/afsprakenstelsel/10-5-5-twiin-05-retrieve-resource/) for a detailed description for the retrieval of resources referenced in Task.input:read-available-resources. See [10.5.4 \| Twiin-04 \| Search Resource(s)](/afsprakenstelsel/10-5-4-twiin-04-search-resource/) for a detailed description for the retrieval of resources referenced in Task.input:query-available-resources. |

## Notification task vs workflow task

The FHIR task resource used in the notification payload is not meant to track the status of a workflow or healthcare process that initiated the data exchange. When the data that is exchanged using the Notified Pull pattern serves for instance a patient referral or transfer, the status of that process should be tracked using a separate FHIR task resource that is maintained and hosted by the initiator of that process, i.e. the sending system. To keep a clear distinction between these two task resources, the task resource used as notification payload is referred to as the 'notification task', while the task resource that is used to track a healthcare process or workflow is referred to as a 'workflow task'. The notification task is sent from the sending system to the receiving system using a Push interaction (HTTP POST or PUT), while the workflow task is hosted at the sending system, and can be requested by the receiving system using a Pull interaction.

The use of a notification task as notification payload does not require the presence of a workflow task, but when a Notification task is sent in the context of a workflow that is maintained by the initiator of that workflow using a workflow task, the notification task MUST contain a reference to that workflow task.

## Availability of BSN

For correct handling the BSN should be available as soon as possible, when this is legally required. The sending system has two possibilities:

* The BSN is sent in the[authorization assertion](/afsprakenstelsel/10-4-2-tta-fhir-authorization/) used in the access token request before sending the notification task.

* The BSN is made available through the workflow task resource which is referenced in the basedOn attribute of the notification task resource. The workflow task resource must have a for reference with the identifier filled with the BSN.

The receiving system must support both. Since both variants are possible for the sending system to use, both must be supported by the receiving system, to be able to process from any sending system.
