---
title: "Appendix: Token Request Examples"
slug_ta: "appendix-token-request-examples"
weight: 144
parent: "10-6-2-1-twiin-07-token-request"
ancestors: ["10-technische-kern", "10-6-kern-volume-2b-transactions-gf", "10-6-2-authorization", "10-6-2-1-twiin-07-token-request"]
prev: "10-6-2-1-twiin-07-token-request"
next: "10-6-3-patient-consent-mitz-transacties"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/appendix-token-request-examples.md"
stelselversie: "2.0.0"
---
## Token Request

### request

YAML

    POST /receiver-auth-server/token
    Host: sending-server.example.com
    Content-Type: application/x-www-form-urlencoded

    grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer
    assertion=ew0KICAidHlwIjogIkp[...omitted for brevity...]
    client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
    client_assertion=ew0KICAidHlwIjogIkp[...omitted for brevity...]

### **client_assertion jwt payload**

JSON

    {
     "jti": "4f0dfb37-7f9d-45fa-8187-9e260b80f949",
     "iss": "sending-ehr-issuer-id",
     "iat": "1572468316",
     "exp": "1572468916",
     "aud": "auth-server-id",
     "sub": "sending-ehr-system-id"
    }

### **assertion jwt payload**

JSON

    {
     "jti": "4f0dfb37-7f9d-45fa-8187-9e260b80f949",
     "iss": "sending-ehr-issuer-id",
     "iat": "1572468316",
     "exp": "1572468916",
     "aud": "auth-server-id",
     "sub": "sending-organization-id",
     "user_id": "responsible-user-id",
     "user_role": "responsible-user-role",
     "authorizer": "receiving-organization-id",
     "authorization_base": "ZGFhNDFjY2MtZGFmMi00YjZkLThiNDYtN2JlZDk1MWEyYzk2",
     "patient": "urn:oid:2.16.840.1.113883.2.4.6.3.123456782"
    }
