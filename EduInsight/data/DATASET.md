# Open University Learning Analytics Dataset (OULAD)

Jakub Kuzilek, Martin Hlosta and Zdenek Zdrahal published these anonymised educational records in 2015. The project uses five tables covering student enrolments, registrations, assessments and results across seven modules.

- [Original UCI release and download](https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset) · [Dataset DOI](https://doi.org/10.24432/C5KK69)
- The [Creative Commons Attribution 4.0 International licence](https://creativecommons.org/licenses/by/4.0/) permits redistribution and adaptation with credit, a licence link and an indication of changes. The five CSVs here are unchanged. The two virtual learning environment tables are outside this project.
- The release includes a field reference called `OULAD.names`. The tables below use the CSV headers as written.

## Reading the fields

Types describe the intended values. Pandas may infer a different storage type. A **module** is a course and a **presentation** is a particular run of that course. Day zero is the start of the presentation. Negative day numbers refer to dates before it began.

## courses.csv

Each row describes a course offering.

| Column | Expected type | Meaning |
| --- | --- | --- |
| `code_module` | Text category | Anonymised course code, AAA through GGG |
| `code_presentation` | Text category | Year and start month code, B for February or J for October |
| `module_presentation_length` | Integer | Duration of the offering in days |

## studentInfo.csv

Each row describes a student in one offering.

| Column | Expected type | Meaning |
| --- | --- | --- |
| `code_module` | Text category | Course code |
| `code_presentation` | Text category | Offering period |
| `id_student` | Integer identifier | Anonymised student reference |
| `gender` | Text category | F for female or M for male in the source records |
| `region` | Text category | Geographic area of residence during study |
| `highest_education` | Ordered text | Highest qualification on entry, recorded as No Formal quals, Lower Than A Level, A Level or Equivalent, HE Qualification or Post Graduate Qualification |
| `imd_band` | Ordered text | Index of Multiple Deprivation percentile band for the residential area. Lower bands represent greater deprivation. |
| `age_band` | Ordered text | Age group in years, labelled 0-35, 35-55 or 55<= |
| `num_of_prev_attempts` | Integer | Earlier attempts at this module |
| `studied_credits` | Integer | Credits across modules being studied at the time |
| `disability` | Text flag | Y indicates a declared disability and N indicates none declared |
| `final_result` | Text category | Distinction, Pass, Fail or Withdrawn for this enrolment |

## studentRegistration.csv

Each row records the registration history for one enrolment.

| Column | Expected type | Meaning |
| --- | --- | --- |
| `code_module` | Text category | Course code |
| `code_presentation` | Text category | Offering period |
| `id_student` | Integer identifier | Student reference |
| `date_registration` | Integer | Registration day relative to the start |
| `date_unregistration` | Integer | Withdrawal day relative to the start |

## assessments.csv

Each row defines one assessment for a course offering.

| Column | Expected type | Meaning |
| --- | --- | --- |
| `code_module` | Text category | Course code |
| `code_presentation` | Text category | Offering period |
| `id_assessment` | Integer identifier | Assessment reference |
| `assessment_type` | Text category | TMA for tutor-marked work, CMA for computer-marked work or Exam for the final examination |
| `date` | Integer | Due day relative to the start |
| `weight` | Number | Percentage weight assigned to the assessment. Exams are weighted separately. |

## studentAssessment.csv

Each row records a student's result for an assessment.

| Column | Expected type | Meaning |
| --- | --- | --- |
| `id_assessment` | Integer identifier | Assessment reference |
| `id_student` | Integer identifier | Student reference |
| `date_submitted` | Integer | Submission day relative to the start |
| `is_banked` | Integer flag | 1 for a result carried forward from an earlier offering, 0 otherwise |
| `score` | Number | Mark on a 0–100 scale |

## Relationships and joining identifiers

| Record | Identifiers | Related tables |
| --- | --- | --- |
| Course offering | `code_module`, `code_presentation` | courses, assessments, studentInfo, studentRegistration |
| Enrolment | `code_module`, `code_presentation`, `id_student` | studentInfo, studentRegistration |
| Assessment definition | `id_assessment` | assessments, studentAssessment |
| Student | `id_student` | studentInfo, studentRegistration, studentAssessment |

A student reference can span multiple offerings. The assessment definition supplies the offering context for a student's assessment record.
