---
title: "Controleren autorization_base"
uid: "TW-P-NP-009"
knooppunt: "Eis"
slug: "tw-p-np-009"
status: "Normatief"
vereiste: "MOET"
omschrijving: "De GTK Verzender MOET controleren of de grondslag (`authorization_base`) waarmee de GTK Ontvanger een verzoek doet daadwerkelijk is uitgegeven (aan de GTK Ontvanger)."
functie: []
rol: ["GTK"]
actor: ["GTK Verzender"]
toepassing: ["BgZ Correspondentie"]
patroon: ["Notified Pull"]
implicatie: "Voor de zorgtoepassing BgZ en bijbehorende correspondentie betreft dit de [Autorisatierichtlijn Basisgegevensset Zorg](https://www.aorta-lsp.nl/over-aorta-lsp/autorisatierichtlijnen/autorisatierichtlijn-basisgegevensset-zorg-bgz)"
toetsingscategorie: "Via Twiin"
toetsingsvorm: "Technisch"
niveau: "Generiek"
ingang_stelselversie: "2.0.0"
versie: "1.0"
beheerder: ["Twiin"]
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/pve-notified-pull.md"
opgenomen_in: ["pve-notified-pull", "z1-5-3-bgz-notified-pull-eisen", "z3-5-3-cor-notified-pull-eisen"]
referenties:
  - { titel: "10.4.2 | TTA FHIR - Authorization", link: "/afsprakenstelsel/10-4-2-tta-fhir-authorization/" }
  - { titel: "10.5.5 | Twiin-05 | Retrieve Resource(s)", link: "/afsprakenstelsel/10-5-5-twiin-05-retrieve-resource/" }
relaties:
  - { type: geldt_voor, doel: TW-ZT-BGZC }
wijzigingssoort: "redactioneel"
opvolging: []
---
Wanneer de grondslag niet meekomt in de uitwisseling, is er geen sprake van het notified pull communicatiepatroon en dient de GTK Ontvanger op basis van de in de autorisatierichtlijn beschreven rollen het verzoek te autoriseren.
