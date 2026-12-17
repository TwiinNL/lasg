---
title: "10.4.6 | TTA - Routing (Trial)"
slug_ta: "10-4-6-tta-routing"
weight: 129
parent: "10-4-kern-volume-1b-technical-agreements-gf"
ancestors: ["10-technische-kern", "10-4-kern-volume-1b-technical-agreements-gf"]
prev: "pve-adressering"
next: "pve-routing"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/10-4-6-tta-routing.md"
stelselversie: "2.0.0"
---
> [!WARNING]
>
> **Trial**
>
> The Generic Function Routing is included in the Twiin Agreement Framework as a *trial implementation*. This means that it is not yet normative, but GTKs can use it to test and validate their implementations.
>
> The main reason for assigning trial status to the Generic Function Routing is that it is intended as a complementary function to the [Generic Function Addressing](https://www.generiekefuncties.nl/adressering).
>
> Generic Function Addressing is currently being developed by the Ministry of Health in Programma Landelijk Dekkend Netwerk (LDN). Its architecture is based on the National Healthcare Provider Register (Landelijk Register Zorgaanbieders -- LRZa) as a shared service to which all parties are expected to connect.
>
> As this shared facility is not yet available, the Twiin Agreement Framework currently provides an alternative architecture for Routing. In this approach, the communicating parties retrieve routing information from each other directly. This differs from the architecture envisaged for Generic Function Addressing and is expected to be replaced over time by the architecture based on the LRZa as a shared service.
>
> Generic Function Addressing, including the LRZa as its shared facility, is expected to become available around mid-2027.

Routing is the internal addressing of incoming messages within a healthcare organization, ensuring they reach the correct department, location, or activity. It is an optional extension to the generic addressing function, particularly relevant for larger organizations. Receiving organizations should publish the routing information so sending parties know when and how to use it.

Routing is currently only defined for the use case of sending the BgZ via Notified Pull. A minimal implementation has been chosen, which will initially be supported by a limited number of GTKs. This implementation is not yet suitable for widespread use within this use case or for other use cases.
