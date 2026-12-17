---
title: "Z1.4.3 | BgZ: FHIR examples"
slug_ta: "z1-4-3-bgz-fhir-examples"
weight: 193
parent: "z1-4-bgz-volume-3-content"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-4-bgz-volume-3-content"]
prev: "z1-4-2-bgz-fhir-workflow-task-implementation"
next: "z1-4-4-bgz-autorisatie"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-4-3-bgz-fhir-examples.md"
stelselversie: "2.0.0"
---
## 1. Notification Task

### 1.1. New Notification Task

JSON

    {
     "resourceType": "Task",
     "groupIdentifier": {
       "system": "http://example.com/fhir/NamingSystem/identifier",
       "value": "urn:uuid:484639e6-e647-464c-8722-6e8a73cda4e0"
     },
     "identifier": {
       "system": "http://example.com/fhir/NamingSystem/identifier",
       "value": "urn:uuid:6128cfe7-0e89-4d37-ba90-e4ca3b3fcbbe"
     },
     "status": "requested",
     "intent": "proposal",
     "code": {
       "coding": [
         {
           "system": "http://fhir.twiin.nl/fhir/CodeSystem/TaskCode",
           "code": "pull-notification"
         }
       ]
     },
     "restriction": {
       "period": {
         "end": "2023-10-14T15:36:05+02:00"
       }
     },
     "for": {
       "identifier": {
         "system": "http://fhir.nl/fhir/NamingSystem/bsn",
         "value": "172642863"
       }
     },
     "authoredOn": "2023-04-13T15:01:54+02:00",
     "requester": {
       "agent": {
         "identifier": {
           "system": "http://example.com/fhir/NamingSystem/dummy",
           "value": "sending-ehr-system-id"
         }
       },
       "onBehalfOf": {
         "identifier": {
           "system": "http://fhir.nl/fhir/NamingSystem/ura",
           "value": "sending-organization-id"
         }
       }
     },
     "owner": {
       "identifier": {
         "system": "http://fhir.nl/fhir/NamingSystem/ura",
         "value": "receiving-organization-id"
       }
     },
     "input": [
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/CodeSystem/TaskParameter",
               "code": "authorization-base"
             }
           ]
         },
         "valueString": "ZGFhNDFjY2MtZGFmMi00YjZkLThiNDYtN2JlZDk1MWEyYzk2"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-LaboratoryTestResult-Observation",
               "display": "HCIM LaboratoryTestResult"
             }
           ]
         },
         "valueReference": {
           "reference": "Observation/123456"
         }
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/IHE.MHD.Minimal.DocumentReference",
               "display": "Additional documentation"
             }
           ]
         },
         "valueString": "DocumentReference?status=current"
       }
     ]
    }

### 1.2. Cancel Notification Task

JSON

    {
     "resourceType": "Task",
     "identifier": {
       "system": "http://example.com/fhir/NamingSystem/identifier",
       "value": "urn:uuid:6128cfe7-0e89-4d37-ba90-e4ca3b3fcbbe"
     },
     "status": "cancelled",
     "intent": "proposal",
     "code": {
       "coding": [
         {
           "system": "http://fhir.twiin.nl/fhir/CodeSystem/TaskCode",
           "code": "pull-notification"
         }
       ]
     }
    }

**New Notification Task for BgZ including Additional documentation**
JSON

    {
     "resourceType": "Task",
     "groupIdentifier": {
       "system": "http://example.com/fhir/NamingSystem/identifier",
       "value": "urn:uuid:484639e6-e647-464c-8722-6e8a73cda4e0"
     },
     "identifier": {
       "system": "http://example.com/fhir/NamingSystem/identifier",
       "value": "urn:uuid:6128cfe7-0e89-4d37-ba90-e4ca3b3fcbbe"
     },
     "status": "requested",
     "intent": "proposal",
     "code": {
       "coding": [
         {
           "system": "http://fhir.twiin.nl/fhir/CodeSystem/TaskCode",
           "code": "pull-notification"
         }
       ]
     },
     "restriction": {
       "period": {
         "end": "2023-10-14T15:36:05+02:00"
       }
     },
     "for": {
       "identifier": {
         "system": "http://fhir.nl/fhir/NamingSystem/bsn",
         "value": "172642863"
       }
     },
     "authoredOn": "2023-04-13T15:01:54+02:00",
     "requester": {
       "agent": {
         "identifier": {
           "system": "http://example.com/fhir/NamingSystem/dummy",
           "value": "sending-ehr-system-id"
         }
       },
       "onBehalfOf": {
         "identifier": {
           "system": "http://fhir.nl/fhir/NamingSystem/ura",
           "value": "sending-organization-id"
         }
       }
     },
     "owner": {
       "identifier": {
         "system": "http://fhir.nl/fhir/NamingSystem/ura",
         "value": "receiving-organization-id"
       }
     },
     "input": [
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/CodeSystem/TaskCode",
               "code": "authorization-base"
             }
           ]
         },
         "value": "ZGFhNDFjY2MtZGFmMi00YjZkLThiNDYtN2JlZDk1MWEyYzk2"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://fhir.nl/fhir/StructureDefinition/nl-core-patient",
               "display": "HCIM Patient"
             }
           ]
         },
         "valueString": "Patient?_include=Patient:general-practitioner"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-Payer",
               "display": "HCIM Payer"
             }
           ]
         },
         "valueString": "Coverage?_include=Coverage:payor:Organization&_include=Coverage:payor:Patient"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-TreatmentDirective",
               "display": "HCIM TreatmentDirective"
             }
           ]
         },
         "valueString": "Consent?category=http://snomed.info/sct|11291000146105"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-AdvanceDirective",
               "display": "HCIM AdvanceDirective"
             }
           ]
         },
         "valueString": "Consent?category=http://snomed.info/sct|11341000146107"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-FunctionalOrMentalStatus",
               "display": "HCIM FunctionalOrgMentalStatus"
             }
           ]
         },
         "valueString": "Observation/$lastn?category=http://snomed.info/sct|118228005, "
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-Problem",
               "display": "HCIM Problem"
             }
           ]
         },
         "valueString": "Condition"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-LivingSituation",
               "display": "HCIM LivingSituation"
             }
           ]
         },
         "valueString": "Observation/$lastn?code=http://snomed.info/sct|365508006"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-DrugUse",
               "display": "HCIM DrugUse"
             }
           ]
         },
         "valueString": "Observation?code=http://snomed.info/sct|228366006"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-AlcoholUse",
               "display": "HCIM AlcoholUse"
             }
           ]
         },
         "valueString": "Observation?code=http://snomed.info/sct|228273003"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-TobaccoUse",
               "display": "HCIM TobaccoUse"
             }
           ]
         },
         "valueString": "Observation?code=http://snomed.info/sct|365980008"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-NutritionAdvice",
               "display": "HCIM NutritionAdvice"
             }
           ]
         },
         "valueString": "NutritionOrder"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-Alert",
               "display": "HCIM Alert"
             }
           ]
         },
         "valueString": "Flag"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-AllergyIntolerance",
               "display": "HCIM AllergyIntolerance"
             }
           ]
         },
         "valueString": "AllergyIntolerance"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-MedicationUse",
               "display": "HCIM MedicationUse2"
             }
           ]
         },
         "valueString": "MedicationStatement?category=urn:oid:2.16.840.1.113883.2.4.3.11.60.20.77.5.3|6&_include=MedicationStatement:medication"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-MedicationAgreement",
               "display": "HCIM MedicationAgreement"
             }
           ]
         },
         "valueString": "MedicationRequest?category=http://snomed.info/sct|16076005&_include=MedicationRequest:medication"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-AdministrationAgreement",
               "display": "HCIM AdministrationAgreement"
             }
           ]
         },
         "valueString": "MedicationDispense?category=http://snomed.info/sct|422037009&_include=MedicationDispense:medication"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-MedicalDevice",
               "display": "HCIM MedicalDevice"
             }
           ]
         },
         "valueString": "DeviceUseStatement?_include=DeviceUseStatement:device"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-Vaccination",
               "display": "HCIM Vaccination"
             }
           ]
         },
         "valueString": "Immunization?status=completed"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-BloodPressure",
               "display": "HCIM BloodPressure"
             }
           ]
         },
         "valueString": "Observation/$lastn?code=http://loinc.org|85354-9"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-BodyWeight",
               "display": "HCIM BodyWeight"
             }
           ]
         },
         "valueString": "Observation/$lastn?code=http://loinc.org|29463-7"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-BodyHeight",
               "display": "HCIM BodyHeight"
             }
           ]
         },
         "valueString": "Observation/$lastn?code=http://loinc.org|8302-2,http://loinc.org|8306-3,http://loinc.org|8308-9"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-LaboratoryTestResult-Observation",
               "display": "HCIM LaboratoryTestResult"
             }
           ]
         },
         "valueString": "Observation/$lastn?category=http://snomed.info/sct|275711006&_include=Observation:related-target&_include=Observation:specimen"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-Procedure",
               "display": "HCIM Procedure"
             }
           ]
         },
         "valueString": "Procedure?category=http://snomed.info/sct|387713003"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/zib-Encounter",
               "display": "HCIM Encounter"
             }
           ]
         },
         "valueString": "Encounter?class=http://hl7.org/fhir/v3/ActCode|IMP,http://hl7.org/fhir/v3/ActCode|ACUTE,http://hl7.org/fhir/v3/ActCode|NONAC"
       },
       {
         "type": {
           "coding": [
             {
               "system": "http://fhir.twiin.nl/fhir/NamingSystem/FhirProfile",
               "code": "http://nictiz.nl/fhir/StructureDefinition/IHE.MHD.Minimal.DocumentReference",
               "display": "Additional documentation"
             }
           ]
         },
         "valueString": "DocumentReference?status=current"
       }
     ]
    }
