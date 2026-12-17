---
title: "Release 1.3.1"
slug_ta: "release-1-3-1"
weight: 45
parent: "2-release-informatie"
ancestors: ["2-release-informatie"]
prev: "release-1-4-0"
next: "release-1-3-0"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/release-1-3-1.md"
stelselversie: "2.0.0"
---
Onderstaande tabel toont de belangrijkste wijzigingen die zijn doorgevoerd in deze gepubliceerde release van het Twiin Afsprakenstelsel ten opzichte van de vorige versie. Per wijziging is er ook een verwijzing naar de desbetreffende pagina. Beperkte redactionele wijzigingen zoals herstel van typfouten en evidente verschrijvingen worden niet apart benoemd.

| **Release - Nr** | **Betreft** | **Verwijzing** |
|---|---|---|
| | Patch Release 1.3.1 | |
| 1.3.1 - 11 | Tijdelijke afspraken zijn toegevoegd voor de plek van de activity definition in de dikke en dunne notificatie in afwachting tot expliciete afspraken in de TA Routering. | [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) en [10.5.3 \| Twiin-03 \| Get Workflow Task](/afsprakenstelsel/10-5-3-twiin-03-get-workflow-task/) |
| 1.3.1 - 10 | Voor de token request zijn nieuwe aanvullende afspraken gemaakt: * Een acces token mag maximaal 15 minuten geldig zijn. * Gebruik van jti (JWT ID) is omschreven: hergebruik is niet toegestaan * Een client assertion mag maximaal 5 minuten geldig zijn. * Drie signature algoritmes zijn gespecificeerd voor gebruik binnen Twiin met de expliciete eis om andere algoritmes af te wijzen. * Formaat voor OID en URA als identifier is scherper gesteld bij de user_role, authorizer en patient claims * Parameter voor scope en bijbehorende URL-encoding zijn toegevoegd bij het acces token request | [10.6.2.1 \| Twiin-07 \| Token Request](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/) |
| 1.3.1 - 9 | Details rondom transacties zijn van 10.2.5 verplaatst naar en geconsolideerd in 10.3.7 | [10.4.2 \| TTA FHIR - Authorization](/afsprakenstelsel/10-4-2-tta-fhir-authorization/) en [10.6.2.1 \| Twiin-07 \| Token Request](/afsprakenstelsel/10-6-2-1-twiin-07-token-request/) |
| 1.3.1 - 8 | Input:authorization:base kent nu een kardinaliteit van 1..1 | [10.5.1 \| Twiin-01 \| Send Notification Task](/afsprakenstelsel/10-5-1-twiin-01-send-notification-task/) |
| 1.3.1 - 7 | European Health Dataspace (EHDS) is toegevoegd aan het overzicht van wet- en regelgeving | [7 \| Juridische context](/afsprakenstelsel/7-juridische-context/) |
| 1.3.1 - 6 | Externe link geüpdatet over lokatie PKIo certificaat gegevens (CRL) | [PvE \| Netwerkbeveiliging GTK](/afsprakenstelsel/eisen-netwerkbeveiliging/) eis 5.070 |
| 1.3.1 - 5 | Afspraken over de cancel notification beter toegelicht (in navolging van change 1.3 - 25). * Het versturen van een cancel notification is optioneel en niet verplicht * Het ontvangen van een cancel notification en het bevestigen hiervan is wel verplicht * Over de inhoudelijke verwerking van een cancel notification doet Twiin momenteel geen uitspraak. | [Z1.1.1 \| Uitwisseling BgZ bij verwijzing of overdracht](/afsprakenstelsel/z1-1-1-uitwisseling-bgz-bij-verwijzing-of-overdrac/) aangevuld met een alinea over het annuleren van het verzoek om de BgZ op te vragen. BgZ-2b-trans-06 is optioneel gemaakt[Z1.5 \| BgZ: Eisen](/afsprakenstelsel/z1-5-bgz-eisen/) · [10.5.2 \| Twiin-02 \| Cancel Notification Task](/afsprakenstelsel/10-5-2-twiin-02-cancel-notification-task/) en daarmee ook [Z1.3.2 \| Twiin-02 \| Cancel BgZ Notification Task](/afsprakenstelsel/z1-3-2-twiin-02-cancel-bgz-notification-task/) |
| 1.3.1 - 4 | Aanscherping gebruik TLS-algoritmes. Er wordt enkel gebruik gemaakt van TLS-versies en -algoritmen die zijn geclassificeerd als "goed". Algoritmes van het niveau "voldoende" mogen niet meer gebruikt worden. Ook alle genoemde algoritmes dienen ondersteund te worden. | Wijziging van eis 5.030 in [PvE \| Netwerkbeveiliging GTK](/afsprakenstelsel/eisen-netwerkbeveiliging/) Aanvulling in [10.4.8 \| Network level security](/afsprakenstelsel/10-4-8-netwerk-level-security/) dat het Twiin afsprakenstelsel aangepast zal worden als genoemde algoritmes worden gedeclassificeerd naar "voldoende" of "uit te faseren". |
| 1.3.1 - 3 | DNSSEC dient ondersteund te worden. Nieuwe eisen in [PvE \| Netwerkbeveiliging GTK](https://vzvz.atlassian.net/wiki/spaces/Twiin/pages/1009615121/PvE+Netwerkbeveiliging+GTK): 5.080 en 5.090 | [PvE \| Netwerkbeveiliging GTK](/afsprakenstelsel/eisen-netwerkbeveiliging/) |
| 1.3.1 - 2 | 9.4 nieuwe eis 1.4: De GtK Leveranciers hebben beleid m.b.t. reguliere scans van stacks en het beleid m.b.t. encryptie conform NEN 7510:2024. | [9.3 \| Validatievoorwaarden GTK](/afsprakenstelsel/9-3-validatievoorwaarden-gtk/) |
| 1.3.1 - 1 | Scherper beschreven naar welke onderdelen van de autorisatierichtlijn BgZ wordt verwezen. Het gaat om een samenvoeging van twee tabellen uit de autorisatierichtlijn: de autorisatiematrix uit paragraaf 3.5.3 en de arts-specialisaties (rolcode 01.\*) uit tabel uit paragraaf 3.4. | [Z1.4.4 \| BgZ: Autorisatie](/afsprakenstelsel/z1-4-4-bgz-autorisatie/) |
