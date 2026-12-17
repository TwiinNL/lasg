---
title: "Z1.3.5 | Twiin-05 | Retrieve BgZ Resource"
slug_ta: "z1-3-5-twiin-05-retrieve-bgz-resource"
weight: 202
parent: "z1-3-bgz-volume-2-transactions"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-3-bgz-volume-2-transactions"]
prev: "z1-3-4-twiin-04-search-bgz-resource-s"
next: "z1-3-7-twiin-07-token-request"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-3-5-twiin-05-retrieve-bgz-resource.md"
stelselversie: "2.0.0"
---
> [!NOTE]
>
> This page is the same as the generic [10.5.5 \| Twiin-05 \| Retrieve Resource(s)](/afsprakenstelsel/10-5-5-twiin-05-retrieve-resource/)

This page describes the transaction of the retrieval of the FHIR® resources.

> [!NOTE]
>

> [!NOTE]
> In the communication pattern notified pull these resources are referenced in the input field of the Notification or Workflow Task.
> >
> > These input fields contain valueReference in the input slice: read-available-resource.
>
> ## Scope
>
> ![10.5.5 Twiin-05 Retrieve Resource.bmp](/images/ta200/258aa1a6-10.5.5-Twiin-05-Retrieve-Resource.bmp)
>
> This transaction supports the request of resources by the Requesting System to the Resource Server.
>
> ## Use Case Roles
>
> **Actor:** Requesting GTK
>
> **Role:** Sends a request for a specific resource on behalf of a retrieving user
> In the communication pattern notified pull, this is the Receiving GTK.

**Actor:** Responding GTK

**Role:** Processes the request and responds with the requested resource

> [!NOTE]
> Note: In the communication pattern notified pull, this is the Sending GTK.

## Referenced Standards

* HL7® FHIR® standard STU3 <https://hl7.org/fhir/stu3>

## Messages

### Request message

The requesting GTK wants to obtain the resources that were referenced in the Task. These resources are retrieved using a FHIR® read interaction, i.e. executing an HTTP GET request to the resource servers FHIR® endpoint. If there is a relative path, the input valueReference must be appended to the FHIR® base-url.

    GET [base]/<ResourceType>/<id>

> [!WARNING]
> The requesting GTK may provide the HTTP Accept header. Valid values for this header are *application/fhir+json* or *application/fhir+xml*. If none is set, the resource server will use its default.

### Response message

The responding GTK returns the resource that is requested.

The payload of this message is the requested FHIR® resource. This message is returned to the requesting GTK.

The media type of the HTTP body must be either *application/fhir+json* or *application/fhir+xml*, based on the Accept header or default response content type.

When an error occurs an OperationOutcome resource must be returned with more details on the reason.

The HTTP response must be accompanied with the correct HTTP status code, e.g.:

* `200` OK - The search was processed and a valid response was returned

* `401` Not Authorized - Authorization is required for the interaction that was attempted

* `404` Not Found - The resource could not be found

* `410` Gone - The resource was deleted

The requesting GTK processes the response according to application defined rules.
