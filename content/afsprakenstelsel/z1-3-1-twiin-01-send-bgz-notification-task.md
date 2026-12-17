---
title: "Z1.3.1 | Twiin-01 | Send BgZ Notification Task"
slug_ta: "z1-3-1-twiin-01-send-bgz-notification-task"
weight: 198
parent: "z1-3-bgz-volume-2-transactions"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-3-bgz-volume-2-transactions"]
prev: "z1-3-bgz-volume-2-transactions"
next: "z1-3-2-twiin-02-cancel-bgz-notification-task"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-3-1-twiin-01-send-bgz-notification-task.md"
stelselversie: "2.0.0"
---
> [!NOTE]
>
> This section is the same as the generic [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/)

This section describes the transaction needed for the notification.

## Scope

![10.5.1 Twiin-01 Send Notification Task.bmp](/images/ta200/fc614c75-10.5.1-Twiin-01-Send-Notification-Task.bmp)

This transaction delivers a notification from the Sending GTK to the Receiving GTK.

## Use Case Roles

**Actor:**Sending GTK

**Role:**Sends Notification Tasks on behalf of an originating user or organization

**Actor:**Receiving GTK

**Role:** Receives and processes Notification Tasks

## Referenced Standards

* HL7® FHIR® standard STU3 <https://hl7.org/fhir/stu3>

## Messages

### Request message

The Notification message is sent by the Sending GTK when it needs to notify the Receiving GTK about one or more FHIR® resources that have been made available to the Receiving GTK.

The Notification that is sent to the Receiving GTK must be able to convey at least the following details:

* Identification of Sending GTK, Sending Organization and practitioner

* Identification of Receiving Organization

* References to individual FHIR® resources that have been made available at the Sending GTK

* FHIR® search or read queries that can be used to retrieve FHIR® resources that have been made available at the Sending GTK

* Authorization base (see [10.6.2.1 \| Twiin-07 \| Token Request \| Authorization base](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-base) )

The payload of this message consists of a <https://hl7.org/fhir/stu3/task.html> resource that contains at least the details mentioned above. This message is sent to communicate both a new and an updated data set to the Receiving GTK. The message results in a Task instance that will be referred to as the Notification Task.

> [!NOTE]
> For the time being, the STU3 version of the FHIR® standard will be used because this TA will first be applied in the context of the BgZ (Basisgegevensset Zorg). Within that context, data is exchanged based on FHIR® STU3. As soon as data has to be exchanged using the Notified Pull pattern for newer FHIR® versions, it becomes opportune to provide or adopt a specification of the Notification for the corresponding FHIR® version.

The Sending GTK must initiate the Notification message using a [create](https://hl7.org/fhir/STU3/http.html#create) interaction, i.e. sending an HTTP POST request to the Task endpoint of the Receiving GTK.

The media type of the HTTP body must be either *application/fhir+json* or *application/fhir+xml*.

When generating the Notification message, the Sending GTK must set the Task attributes as specified in the table below. For complete information on constructing a FHIR® Task Resource, see <https://hl7.org/fhir/stu3/task.html> .

|---|---|---|
| **Attribute** | **Card.** | **Description** |
| **definitionReference** | 0..1 | This element will be used for routing purposes. The value could determine the organisational unit which will handle the notification. The display of this reference should be filled if no reference to a workflow Task exists and this value shall reference a valid ActivityDefinition resource.

> [!NOTE]
> See also: [10.4.5 \| TTA - Addressing](/afsprakenstelsel/10-4-5-tta-addressing/)

> [!INFO]
> The referenced ActivityDefinition may be retrieved by the requesting system using transaction [Twiin-08](/afsprakenstelsel/10-5-11-twiin-08-get-activitydefinition-plandefinition/). This allows the requesting system to obtain additional information on: * the expected action or workflow step * required or expected input for processing the notification * any constraints relevant for interpreting or handling the Task The retrieval of the ActivityDefinition is based on the reference provided in the definitionReference element. The requesting system may resolve this reference and perform a FHIR read interaction as specified in [Twiin-08](/afsprakenstelsel/10-5-11-twiin-08-get-activitydefinition-plandefinition/). If the referenced ActivityDefinition includes a reference to a PlanDefinition, this may optionally be retrieved by the requesting system to obtain additional workflow context. |

| **basedOn** | 0..\* | Optional reference to a [request-Type resource](https://hl7.org/fhir/workflow.html#list) that produced this event. If a workflow has been initiated and a Workflow Task is present, this must be referenced. |
| **groupIdentifier** | 1..1 | Unique identifier of the data set that is made available. An update to an existing data set at the Sending GTK triggers a new Notification Task, and thus a new Notification Task instance. Multiple Notifications Tasks on the same data set must share one unique identifier so that the Receiving GTK can identify them as relating to the same data set at the Sending GTK. |
| **identifier** | **1** ..**1** | Business identifier of the task. This is a required field for traceability and cancellation of individual Notifications. |
| **status** | 1..1 | The state communicated by this event. Fixed value: * requested

> [!NOTE]
>

> [!NOTE]
> See also: <https://hl7.org/fhir/stu3/valueset-request-status.html>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
>
> | **intent**                           | 1..1          | Indicates the "level" of actionability associated with the Task. Preferred value: * proposal See also: <https://hl7.org/fhir/stu3/valueset-request-intent.html>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

| **code.coding** | **1**..1 | A code briefly describing what the task involves: * system = "http://fhir.twiin.nl/fhir/CodeSystem/TaskCode" * code = "pull-notification" |
| **restriction.period** | 0..1 | The period during which the data will be available for retrieval. |
| **requester.agent.identifier** | 1..1 | Identifier of the system that created this Notification. This could be the originating EHR System or the routing gateway system, dependent on which system created the Notification Task. |
| **requester.onBehalfOf.identifier** | **1**..1 | Identifier of the Organization at which the data has been made available. The identifier shall be in the system "http://fhir.nl/fhir/NamingSystem/ura" |
| **owner.identifier** | **1**..1 | Identifier of the Receiving Healthcare Organization. The identifier shall be in the system "http://fhir.nl/fhir/NamingSystem/ura" |
| **input:authorization-base** | **1** ..**1** | The [10.6.2.1 \| Twiin-07 \| Token Request \| Authorization base](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-base) to be used when retrieving the data. Constraints: * type.coding * system = "http://fhir.twiin.nl/fhir/CodeSystem/TaskParameter" * code = "authorization-base". * valueString |
| **input:get-workflow-task** | 0..1 | An indicator to show whether or not all available resources are part of this Notification. Constraints: * type.coding * system = "http://fhir.twiin.nl/fhir/CodeSystem/TaskParameter" * code = "get-workflow-task" * valueBoolean Where valueBoolean: * true, the basedOn Workflow Task must be retrieved to get all available resources; * false (default), all available resources are available in the next (two) input slices.

> [!NOTE]
> If this input slice is not added, the presumed value shall be false.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

| **input: read-available-resource** | 0..\* | The FHIR®-read interactions that can be performed to retrieve the data that was made available. Constraints: * type.coding (one or more of:) * *Generic typing:* * system = "http://hl7.org/fhir/restful-interaction" * code = "read" * *SNOMED CT typing****(deprecated)****:* * system = "http://snomed.info/sct" * code = a SNOMED CT code * *LOINC typing****(deprecated)****:* * system = "http://loinc.org" * code = a LOINC code * *FHIR profile typing* ***(prefered)***: * system = "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile" * code = a FHIR profile-id, e.g. "http://nictiz.nl/fhir/StructureDefinition/zib-DrugUse" * valueReference format * \[resourcetype\]/\[id\] Where: * resourcetype denotes a FHIR® resourcetype; * id represents a logical id of a FHIR® resource instance. |
| **input: query-available-resources** | 0..\* | The FHIR®-search interactions that can be performed to retrieve the data that was made available. Constraints: * type.coding (one or more of:) * *Generic typing:* * system = "http://hl7.org/fhir/restful-interaction" * code = "search-type" * *SNOMED CT typing****(deprecated)****:* * system = "http://snomed.info/sct" * code = a SNOMED CT code * LOINC typing***(deprecated)***: * system = "http://loinc.org" * code = a LOINC code * *FHIR profile typing* ***(prefered)***: * system = "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile" * code = a FHIR profile-id, e.g. "http://nictiz.nl/fhir/StructureDefinition/zib-DrugUse" * valueString format * \[resourcetype\]{?\[parameters\]} Where: * Resourcetype denotes a FHIR® resourcetype; * parameters can be added to refine a FHIR®-search. |

The Sending GTK MAY choose not to list the available FHIR® resources in Task.input. In that case, the Sending GTK MUST provide a reference to a Workflow Task resource in Task.basedOn. This Workflow Task MUST list the available FHIR® resources in Task.input, in the same format that is specified for the Notification Task. Additionally, in this case the Notification Task MUST have an entry in Task.input with the following values:

* Task.input.type.coding.system: "http://fhir.twiin.nl/fhir/CodeSystem/TaskParameter"

* Task.input.type.coding.value: "get-workflow-task"

* Task.input.valueBoolean: true

The Receiving GTK must accept both media types *application/fhir+json* and *application/fhir+xml*.

On receiving the submission, the Receiving GTK must validate the resource and respond with one of the HTTP codes defined in the [10.5.1 \| Twiin-01 \| Send Notification Task \| Response message](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/#response-message) .

The Notification should trigger an event in the Receiving GTK to facilitate the expected Pull.

Persistence of the Notification Task as a FHIR® resource is not required, whether it is necessary to persist is purely up to the receiving GTK and its internal implementation.

When the data set for which a Notification message has been sent is updated in the Sending GTK, the Sending GTK must inform the Receiving GTK about this update by sending a new Notification Message. In this case, Task.input:read-available-resource and Task.input:query-available-resources should only list the updated FHIR® resources. This way, the update can be communicated as a delta to the original data set. This relieves the Receiving GTK of determining which resources have changed in a larger set of resources. Note that the value of Task.identifier for the new Notification Task must differ from the value of Task.identifier Notification Task for the original data set, while the value of Task.groupIdentifier must be the same for all Notification Tasks on the same data set. This way, consecutive Notification Tasks on the same data set can be related to each other by the value of Task.groupIdentifier.

### Response message

To enable the Sending GTK to know the outcome of technical / syntactic processing of the Notification Task, the Receiving GTK must return either an empty body or an OperationOutcome resource. This body must be accompanied with the correct HTTP status code, e.g.:

* `200` OK -- Notification received and not persisted.

* `201` Created -- Notification received and persisted. In this case http-headers Location and Etag should be filled.

* `400` Bad Request -- Notification could not be parsed or failed basic FHIR® validation rules.

* `404` Not Found -- Resource type not supported, or wrong endpoint.

* `412` Precondition Failed -- The processing of the Notification Task could not be finished, since the criteria were not selective enough.

* `422` Unprocessable Entity -- The Notification Task resource violated applicable server business rules. This should be accompanied by an OperationOutcome resource providing additional detail.

Whether or not the resources referenced from any of the input elements can be retrieved shall not be a factor in the HTTP status.

The Sending GTK processes the response according to application defined rules.
