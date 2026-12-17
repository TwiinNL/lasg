---
title: "Z1.4.1 | BgZ: FHIR Task reference codes"
slug_ta: "z1-4-1-bgz-fhir-task-reference-codes"
weight: 205
parent: "z1-4-bgz-volume-3-content"
ancestors: ["twiin-implementatiewijzer-zorgtoepassingen", "z1-bgz-implementatiewijzer-basisgegevensset-zorg", "z1-4-bgz-volume-3-content"]
prev: "z1-4-bgz-volume-3-content"
next: "z1-4-2-bgz-fhir-workflow-task-implementation"
bron: "https://afsprakenstelsel.twiin.nl/normatief/ta200/z1-4-1-bgz-fhir-task-reference-codes.md"
stelselversie: "2.0.0"
---
> [!WARNING]
>
> This list contains the SNOMED CT and LOINC codes for typing Task.input as described in [Z1.3.1 \| Twiin-01 \| Send BgZ Notification Task](/afsprakenstelsel/z1-3-1-twiin-01-send-bgz-notification-task/), where FHIR profile typing is preferred. The list will be withdrawn when 10.3.1 \| TTA FHIR - Harmonized Notified Pull (v2.x) is included in the Twiin afsprakenstelsel.

Every input reference in the FHIR Tasks for BgZ can be coded specific to the part. The codes of all HCIMs used in the BgZ are in the table below.

| HCIM | Code | System |
|---|---|---|
| Patient MaritalStatus ContactPerson HealthProfessional | 79191-3 | http://loinc.org |
| Payer | 48768-6 | http://loinc.org |
| TreatmentDirective | 11291000146105 | http://snomed.info/sct |
| AdvanceDirective | 11341000146107 | http://snomed.info/sct |
| FunctionalOrMentalStatus | 47420-5 | http://loinc.org |
| Problem | 11450-4 | http://loinc.org |
| LivingSituation | 365508006 | http://snomed.info/sct |
| DrugUse | 228366006 | http://snomed.info/sct |
| AlcoholUse | 228273003 | http://snomed.info/sct |
| TobaccoUse | 365980008 | http://snomed.info/sct |
| NutritionAdvice | 11816003 | http://snomed.info/sct |
| Alert | 75310-3 | http://loinc.org |
| AllergyIntolerance | 48765-2 | http://loinc.org |
| MedicationAgreement | 16076005 | http://snomed.info/sct |
| AdministrationAgreement | 422037009 | http://snomed.info/sct |
| MedicationUse2 | 422979000 | http://snomed.info/sct |
| MedicalDevice | 46264-8 | http://loinc.org |
| Vaccination | 11369-6 | http://loinc.org |
| BloodPressure | 85354-9 | http://loinc.org |
| BodyWeight | 29463-7 | http://loinc.org |
| BodyHeight | 8302-2 | http://loinc.org |
| LaboratoryTestResult | 15220000 | http://snomed.info/sct |
| Procedure | 47519-4 | http://loinc.org |
| Encounter | 46240-8 | http://loinc.org |
| PlannedCareActivityForTransfer | 18776-5 | http://loinc.org |
