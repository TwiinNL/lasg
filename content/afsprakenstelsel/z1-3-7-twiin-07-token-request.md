---
title: "Z1.3.7 | Twiin-07 | Token Request"
slug_ta: "z1-3-7-twiin-07-token-request"
weight: 203
parent: "z1-3-bgz-volume-2-transactions"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-3-bgz-volume-2-transactions"]
prev: "z1-3-5-twiin-05-retrieve-bgz-resource"
next: "z1-4-bgz-volume-3-content"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-3-7-twiin-07-token-request.md"
stelselversie: "2.0.0"
---
> [!NOTE]
>
> This page is the same as the generic [10.3.7 \| Twiin - 07 \| Token Request](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/)

This page describes the transaction of the retrieval of the OAuth tokens

## Scope

![image-20231030-142053.png](/images/ta200/03f80533-image-20231030-142053.png)

This transaction supports the request of an authentication token by the Requesting System to the Resource Server.

## Use Case Roles

**Actor:**Authorization Client

**Role:**Client requesting an access token to authorize RESTful transactions

**Actor:**Authorization Server

**Role:** Server that grants access tokens

## Relevant Standards

* *OAuth 2.1*: The OAuth 2.1 Authorization Framework, published as draft-ietf-oauth-v2-1-01, 1 February 2021.

* *JWT Access Token*: JSON Web Token (JWT) Profile for OAuth 2.0 Access Tokens, published as draft-ietf-oauth-access-token-jwt-10, September 2020.

* *RFC4648*: The Base16, Base32, and Base64 Data Encodings, October 2006

* RFC6749: The OAuth 2.0 Authorization Framework, October 2012.

* *RFC7519*: JSON Web Token (JWT), May 2015.

* *RFC7522*: Security Assertion Markup Language (SAML) 2.0 Profile for OAuth 2.0 Client Authentication and Authorization Grants, May 2015.

* *RFC7523*: JSON Web Token (JWT) Profile for OAuth 2.0 Client Authentication and Authorization Grants, May 2015.

* *RFC7515*: JSON Web Signature (JWS), May 2015.

* *RFC7518*: JSON Web Algorithms (JWA), May 2015.

* *RFC8705*: OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens, February 2020.

## Messages

### Request message

The resource server must be able to authenticate the client as a trusted client. The client is specified as the **system** that submits the access token request (not to be confused with the **organization** for which that system is acting). The OAuth specs leave room for different authentication methods for client authentication. The authentication methods that are proposed in the OAuth 2.0 core specifications (<https://www.rfc-editor.org/rfc/rfc6749.html#section-2.3>) all rely on the exchange of shared secrets. The use of shared secrets is considered as a security risk since they are prone to leakage. The use of an authentication method that relies on digital signatures using asymmetric cryptography offers better security. Therefore, the client must authenticate itself by providing a client assertion by means of a signed JWT as specified in <https://www.rfc-editor.org/rfc/rfc7523#section-2.2>.

The client assertion is a JWS Compact Serialized JWT that consists of a header, a payload, and a signature. The signature is created using a key pair belonging to the initiating system or to a third party trusted by the initiating system.

The header carries the claims listed below:

|---|---|---|
| **Claim** | **Description** | **Required** |
| **typ** | Token type, must be "JWT" | Yes |
| **alg** | Cryptographic algorithm used to sign the client assertion. See <https://www.rfc-editor.org/rfc/rfc7518#section-3.1> . All algorithms are described at [10.6.2.1 \| Twiin-07 \| Token Request \| Signature Algorithms](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#signature-algorithms). | Yes |
| **kid** | Identifier of the key pair used to sign this JWT. See <https://www.rfc-editor.org/rfc/rfc7515#section-4.1.4>. | Yes |

The payload contains a set of claims listed below:

|---|---|---|
| **Claim** | **Description** | **Required** |
| **jti** | Unique identifier of the client assertion. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.7>.

> [!NOTE]
>

> [!NOTE]
> The jti (JWT ID) is a unique identifier for a token and must not be reused. An assertion containing a duplicate jti (i.e., one that has been previously processed) shall be rejected to prevent replay attacks. Implementations should maintain a mechanism to track used jti values for the duration of their validity period. | Yes          |

| **iss** | Identifier of the system that issued the client assertion. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.1> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>. | Yes |
| **iat** | The time at which the client assertion was issued. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.6>.

> [!NOTE]
> If there is an agreed age of a client assertion.                                                                                                                                                                                                                                                                        | Conditional  |

| **exp** | The expiration time on or after which the client assertion shall not be accepted for processing. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.4> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>.

> [!NOTE]
>

> [!NOTE]
> The expiration time (exp) claim in the assertion shall not exceed 5 minutes (300 seconds) from the time of issuance. Any assertion with an exp value set beyond this limit must be rejected.                  | Yes          |

| **nbf** | The time before which the token shall not be accepted for processing. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.5> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>. | No |
| **aud** | Identifier of the authorization server token endpoint where this client assertion is to be used. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.3> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>. | Yes |
| **sub** | Identifier of the OAuth client that requests access. This claim must match the value of the client_id parameter in the access token request. Note that the client is specified as the system that submits the access token request. | Yes |

The Issuer of the client assertion may include additional claims in the assertion, but the Issuer shall not require the authorization server to process these claims.

The exchange of the public key that corresponds to the private key that was used to sign the client assertion between the Assertion Issuer and the authorization server is beyond the scope of this normative specification. This is the added value of Twiin. Twiin unambiguously describes the agreements that system providers typically need to make with each other.Note that the authorization server can authenticate the client on network level by the client certificate that the client must present during the mTLS handshake (see section [Network level security](/afsprakenstelsel/10-4-2-tta-fhir-authorization/)). In theory, this could be used by the authorization server to authenticate the client on application level. However, this may cause problems since it introduces additional and potentially unwanted requirements on TLS termination and related matters. Therefore, a client must always provide a client assertion in the access token request.

#### Authorization grant

OAuth 2.0 requires the use of an authorization grant to request an access token. As specified in <https://www.rfc-editor.org/rfc/rfc6749#section-1.3> "an authorization grant is a credential representing the resource owner's authorization (to access its protected resources) used by the client to obtain an access token." OAuth 2.0 specifies several different authorization grants. Additionally, there are several RFC's that specify extension grants, e.g. <https://www.rfc-editor.org/rfc/rfc6749#section-4.5>. Because this TA applies to situations where a resource client is acting on behalf of a user (health professional) that works for an organization (healthcare provider), the use of the JWT Bearer Assertion authorization grant as specified in <https://www.rfc-editor.org/rfc/rfc7523#section-2.1> is the most suitable authorization grant. This means that the resource client must provide an authorization assertion in each access token request to identify the acting user, organization, and authorization base to prove that it is authorized to access the requested data. This authorization assertion acts as the authorization grant that the client can present to prove that it is authorized to access the protected resources.

The authorization assertion is a JWS Compact Serialized JWT that consists of a header, a payload, and a signature. The signature is created using a key pair belonging to the initiating organization or to a third party trusted by the initiating organization.

The header carries the claims listed below:

|---|---|---|
| **Claim** | **Description** | **Required** |
| **typ** | Token type, must be "JWT" | Yes |
| **alg** | Cryptographic algorithm used to sign the authorization assertion. See <https://www.rfc-editor.org/rfc/rfc7518#section-3.1> . All algorithms are described at [10.6.2.1 \| Twiin-07 \| Token Request \| Signature Algorithms](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#signature-algorithms). | Yes |
| **kid** | Identifier of the key pair used to sign this JWT. See <https://www.rfc-editor.org/rfc/rfc7515#section-4.1.4>. | Yes |

The payload contains a set of claims that carry information required by NEN 7512 and NEN 7513.

|---|---|---|
| **Claim** | **Description** | **Required** |
| **jti** | Unique identifier of the authorization assertion. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.7>. The jti (JWT ID) is a unique identifier for a token and must not be reused. An assertion containing a duplicate jti (i.e., one that has been previously processed) shall be rejected to prevent replay attacks. Implementations should maintain a mechanism to track used jti values for the duration of their validity period. | Yes |
| **iss** | Identifier of the system that issued the authorization assertion. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.1> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>. | Yes |
| **iat** | The time at which the authorization assertion was issued. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.6>.

> [!NOTE]
> This is only required if there is an agreed age of an authorization assertion.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Conditional  |

| **exp** | The expiration time on or after which the authorization assertion shall not be accepted for processing. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.4> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>. The expiration time (exp) claim in the assertion shall not exceed 5 minutes (300 seconds) from the time of issuance. Any assertion with an exp value set beyond this limit must be rejected. | Yes |
| **nbf** | The time before which the token shall not be accepted for processing. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.5> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>. | No |
| **aud** | Identifier of the authorization server token endpoint where this authorization assertion is to be used. See <https://www.rfc-editor.org/rfc/rfc7519#section-4.1.3> and <https://www.rfc-editor.org/rfc/rfc7523.html#section-3>. | Yes |
| **sub** | Identifier of the **healthcare organization**that requests access. **URA nummer** is mandatory, *additionaly*other identifiers may be added. The codesystem (`issuing_system`) for the identifier is also mandatory. For the URA this is OID: 2.16.528.1.1007.3.3 [5.1 \| Vertrouwen: Identificatie](/afsprakenstelsel/5-1-vertrouwen-identificatie/)

> [!WARNING]
>

> [!WARNING]
>

> [!INFO]
> Allowed format for this identifier is: * `http://fhir.nl/fhir/NamingSystem/ura|<URA>`                                                                                                                                                                                                                                                                                                                 | Yes          |
>
> | **sub_role**           | Code of the type of the **organization** (healthcare supplier) that requests access. **RoleCodeNL** is mandatory. The codesystem (`issuing_system`) for the identifier is also mandatory. For the RoleCodeNL this is OID: 2.16.840.1.113883.2.4.15.1060
>
> > [!NOTE]
> > Sub role is required when the responding party needs to check the patient consent. For instance when a user does not have an authorization base when requesting patient information.                                                                                                                                                                                                                                                                                                                 | Conditional  |
>
> | **user_id**            | Identifier of the **responsible user**(healthcare professional) who requests access.
>
> > [!WARNING]
> > **Preferred: UZI nummer** Allowed formats for this identifier are: * `urn:oid:2.16.528.1.1007.3.1.<UZI>` (without leading zero of UZI) * `http://fhir.nl/fhir/NamingSystem/uzi-nr-pers|<UZI>` [5.1 \| Vertrouwen: Identificatie](/afsprakenstelsel/5-1-vertrouwen-identificatie/)
>
> > [!WARNING]
> > **User or system** In some cases a system is allowed to access data without a specific user being involved. Whenever there is a request for patient information, the identifier of the responsible user MUST be communicated. The only known exception to this rule is the retrieval of the Workflow Task that is requested based on the Notification Task in the TTA Notified Pull. | Yes          |
>
> | **user_role**          | Code of the role of the responsible user (healthcare professional) who requests access.
>
> > [!WARNING]
> > **Preferred: UZI rolcode** Allowed formats for this code are: * `urn:oid:2.16.840.1.113883.2.4.15.111.<UZI rolcode` (without leading zero, both before and after the . within the UZI rolcode) * `http://fhir.nl/fhir/NamingSystem/uzi-rolcode|<UZI rolcode>` [5.1 \| Vertrouwen: Identificatie](/afsprakenstelsel/5-1-vertrouwen-identificatie/)
>
> > [!NOTE]
> > User identification (user_id and user_role claims) is only required in the authorization assertion when access to patient data is requested. This implies that these claims are not required in authorization assertions used in access token requests for Notification endpoints.                                | Conditional  |
>
> | **authorizer**         | Identifier of the **healthcare organization**that grants access. **URA nummer** is mandatory, *additionaly*other identifiers may be added. The codesystem (`issuing_system`) for the identifier is also mandatory. For URA this is OID: 2.16.528.1.1007.3.3 [5.1 \| Vertrouwen: Identificatie](/afsprakenstelsel/5-1-vertrouwen-identificatie/) Allowed format for this identifier is: * `http://fhir.nl/fhir/NamingSystem/ura|<URA>`                                                                                                                                                                                                                                                                                                                       | Yes          |
> | **authorization_base** | See [Authorization base](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-base)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | No           |
> | **patient**            | Identifier of the patient for whom data is exchanged. [5.1 \| Vertrouwen: Identificatie](/afsprakenstelsel/5-1-vertrouwen-identificatie/) Allowed format for this identifier is: * `urn:oid:2.16.840.1.113883.2.4.6.3.<BSN>` (without leading zero of BSN)

> [!NOTE]
> Patient identification is only required when the Sending System requests access to the Notification endpoint of the Receiving System and the Sending System does not provide a Workflow Task that refers to a Patient resource containing the BSN of the patient. This way, the Receiving System is always able to identify a patient by BSN based on a Notification. The Receiving System must support receiving the BSN through the patient claim.                                             | Conditional  |

The Issuer of the authorization assertion may include additional claims in the authorization assertion, but the Issuer shall not require the authorization server to process these claims.

The exchange of the public key that corresponds to the private key that was used to sign the authorization assertion between the Assertion Issuer and the authorization server is beyond the scope of this normative specification. Therefore, system vendors have to make mutual agreements about the exchange of these public keys.

#### Authorization scope

The scope defines the requested access to the FHIR Server as specified in <https://www.rfc-editor.org/rfc/rfc6749#section-3.3> . If a scope is provided in the access token request or access token response, it must be expressed in a string of space delimited scopes as defined in <http://hl7.org/fhir/smart-app-launch/scopes-and-launch-context.html#scopes-for-requesting-clinical-data> . The following additional requirements apply to the scope values:

* When requesting an access token for a Notification endpoint at the Receiving System, the scope value must be one of:

  * system/Task.c?code=http://fhir.twiin.nl/fhir/CodeSystem/TaskCode\|pull-notification (create)

  * system/Task.u?code=http://fhir.twiin.nl/fhir/CodeSystem/TaskCode\|pull-notification (update)

* When requesting an access token for a FHIR endpoint at the Sending System, the query parameters in the scopes must match (a subset of) the queries in the FHIR search requests listed in Task.input of the Notification Task (see [Notification message](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/)).

The client must provide the requested scope in the access token request, except for cases where an authorization base is provided in the access token request as part of the authorization assertion.

The authorization server must provide the granted access scope in the access token response in accordance with <https://www.rfc-editor.org/rfc/rfc6749#section-5.1> and the requirements mentioned above. The issued access token must grant access to the granted scope that the authorization server specifies in the access token response. If an authorization base is present, the granted scope must be equal to or less than the scope that can be derived from that authorization base.

#### Access token request

Based on the paragraphs above each access token request contains the parameters listed below:

|---|---|---|
| **Parameter** | **Value** | **Required** |
| **grant_type** | "urn:ietf:params:oauth:grant-type:jwt-bearer" | Yes |
| **assertion** | JWT authorization assertion as specified in paragraph [Authorization grant](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-grant). | Yes |
| **client_assertion_type** | "urn:ietf:params:oauth:client-assertion-type:jwt-bearer" | Yes |
| **client_assertion** | JWT client assertion as specified in paragraph [Request message](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#request-message). | Yes |
| **client_id** | ID of the resource client. This ID is issued by the authorization server. The value of the "client_id" parameter must identify the same client as is identified by the client assertion. | Yes |
| **scope** | Space separated list of requested scopes, see paragraph [Authorization scope](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-scope).

> [!INFO]
> The scope must not be encoded before the `x-www-form-urlencoded` encoding. e.g. before encoding it should look like: patient/Observation.s?code=http://loinc.org|29463-7 | Conditional  |

Note that the access token request effectively contains two JWT assertions:

1. A client assertion that is used to authenticate the client. This assertion identifies and authenticates the **system** that is requesting access.

2. An authorization assertion that is used as an authorization grant. This assertion identifies both the **organization** and **user** that are requesting access.

Separating client authentication from client authorization in two separate assertions enables the client to select different Assertion Issuers for the two assertions. The targeted authorization server must register both Issuers as trusted Assertion Issuers for a specific client.

#### Access token requirements

The access token will be processed only by the party that issued the access token. Therefore, the form and contents of the token are determined by the authorization server (audience), so the access token is opaque to the resource client. The resource client should not take any dependency on the format or contents of an access token. The authorization server MAY issue certificate bound access tokens as specified in <https://www.rfc-editor.org/rfc/rfc8705> , but this is not mandatory. To enable the server to issue certificate bound access tokens, the client MUST support mTLS for access token and resource requests as specified in section [Network level security: mTLS 1.3](https://vzvz.atlassian.net/wiki/spaces/Twiin/pages/111608606/10.4.8+Network+level+security).

The validity period of an OAuth 2.0 access token shall not exceed 15 minutes. Implementations must ensure that the exp (expiration) claim in the token is set accordingly, with a maximum lifetime of 900 seconds (15 minutes) from the time of issuance.

Clients should be designed to handle token expiration by obtaining a new access token as required.

### Authorization base

When the Sending System receives a request from the Receiving System to access certain data, it is the primary responsibility of the Sending System to verify that the Receiving System is authorized to access that data. When a system receives an authorization base, it shall not use the UZI-rolcode to determine whether access should be granted. When publishing data on a resource server to be collected by the Receiving System, many Sending Systems register the authorization to access that data as an authorization base of some kind. To facilitate that authorization process, the Sending System may submit the authorization base (or a reference to it) to the Receiving System as part of the Notification (see section [Notification message](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/)). If the Receiving System received an authorization base in the Notification, it must include that authorization base in the access token request to the Sending System (see section [Authorization grant](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-grant)). This enables the authorization server of the Sending System to determine if the requested access can be granted based on the provided authorization base.

Since an authorization base is to be processed by the Sending System only, the form and contents of an authorization base are determined by the Sending System. The Receiving System should not take any dependency on the format or contents of an authorization base.

### User authentication

Healthcare professionals are identified in their EHR system by logging in with their personal account. When a user of the Receiving System wants to request resources at the Sending System, the Sending System must be able to identify the user at the Receiving System as a legitimate healthcare professional who is working for the receiving organization before it can provide the requested data. Therefore, the Receiving System must implement the appropriate means to ensure the authenticity of the user.

The Sending System can identify the healthcare professional at the receiving organization that is requesting patient data by the following claims in the authorization assertion of the access token request (see [Authorization grant](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/#authorization-grant)):

* **sub**: Identifier of the healthcare organization

* **user_id**: Identifier of the responsible user (healthcare professional)

* **user_role**: Code of the role of the responsible user (healthcare professional)

The type of identifiers used for organizations and users is beyond the scope of this TA. The same applies to the use of role codes.

### Trust relationships

The picture below shows the different roles involved in the interactions, and clarifies the dependencies between these roles.
![image-20230517-140924.png](/images/ta200/f03e3799-image-20230517-140924.png)

The Sending System hereby performs the following roles:

* Notification Client;

* Resource Server Endpoint.

The Receiving System performs the roles:

* Notification Server Endpoint;

* Resource Client.

Sending System and Receiving System both implement the role of Authorization Server.

The role of Assertion Issuer can be performed by a third-party, but can also be performed by the Sending System or by the Receiving System. Assertion Issuers producing client assertions do not necessarily have to produce authorization assertions as well. Different Issuers can be used for these types of assertions. Before issuing a client assertion or an authorization assertion, the Assertion Issuer has to make sure that applicable requirements regarding user authentication and other mutual security agreements between the Sending System and Receiver System have been met.

Trust and required level of user authentication between parties has to be arranged and agreed upon prior to performing the interaction.

### Signature Algorithms

For verifying cryptographic tokens, we enforce the use of the following algorithms:

* **ES256** (Elliptic Curve P-256 with SHA-256)

* **ES512** (Elliptic Curve P-521 with SHA-512)

* ***PS256*** *(RSASSA-PSS with SHA-256) -- Planned for future use*

Implementations must explicitly reject any other algorithms to ensure security and compliance with best practices.

For signing cryptographic tokens, one of the supported algorithms should be used.
