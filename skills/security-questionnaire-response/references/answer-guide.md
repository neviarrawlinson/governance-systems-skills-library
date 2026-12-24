# Answer Guide

## Evidence Strength

| Evidence | Supports |
|---|---|
| Current system setting, report, or test result | "is enforced", "is encrypted", "is performed" |
| Independent report that covers the product and the control | The control, for the period and scope of the report |
| Approved policy | "our policy requires". It does not support "is enforced". |
| Earlier questionnaire answer | Nothing by itself. Find the evidence behind it. |
| A colleague's message | A lead to follow, not evidence |

Use the organization's own rule for how old evidence may be. If there is none, treat configuration evidence older than 12 months as Needs Owner.

## Common Traps

| Question or Draft | Problem | Better Answer |
|---|---|---|
| "Is MFA enforced for all access?" Yes | One exception makes "all" untrue | "Partially. MFA is enforced for [groups]. [Other access] is protected by [control]." |
| "We are SOC 2 certified" | SOC 2 is an independent examination and report, not a certification | "We have a SOC 2 Type II report for [period], covering [criteria] for [systems]." |
| SOC 2 report for another product | The scope does not cover what the customer is buying | State the scope, and say what covers the product instead |
| SOC 2 period has ended | No independent opinion covers the time since | State the period. Offer a bridge letter if one exists. It is your own statement, not the auditor's. |
| "Do you test annually?" with an older test | The last test is more than 12 months old | Give the date of the last test. Do not write "annually". |
| "Is data encrypted at rest and in transit?" | Two questions, and backups are often missed | Answer each part, and include backups |
| "Will you notify us within 24 hours?" | A new contract promise | Refer to the contract term, and send the request to Legal |
| "Any incidents in the last 24 months?" No | "Incident" can be broader than "breach" | Ask Security and Legal to agree on the facts and the wording. Never answer No when a record shows an event that fits the question. |
| "Is data stored only in [country]?" | Support tools and subprocessors are forgotten | Name the hosting region and the subprocessors that differ |
| "Are you compliant with [law]?" | A legal conclusion | Describe the program and controls. Ask Legal for the wording. |

## Sharing Documents

| Document | Usual Rule |
|---|---|
| Public security page, public policy summary | Share |
| SOC 2 Type II report | A restricted-use report. Share under a confidentiality agreement, by the approved method. |
| SOC 3 report, ISO certificate | Usually public. Check the scope. |
| Penetration test | Share a summary or a letter from the tester. Do not send the full report without Security's approval. |
| Internal policies | Share a table of contents or a summary, unless the owner approves more |
| Open findings, risk register, network diagrams | Do not share without approval from Security and Legal |

## Common Questionnaires

| Name | Source | Note |
|---|---|---|
| SIG | Shared Assessments | Licensed and updated yearly. Confirm the edition. |
| CAIQ | Cloud Security Alliance | Version 4.1 came out in January 2026 and has 283 questions. Version 4.0 is due to be withdrawn in January 2028. Answers can be published in the STAR registry. |
| HECVAT | Higher education community | Used by colleges and universities. Confirm the version. |
| Custom | The customer | Match each question to an approved answer by meaning, not by similar words |

A completed standard questionnaire may satisfy a custom one. Offer it first when the customer allows it.

## Insurance Applications

An untrue answer can put the coverage at risk. The authorized signer must see every Qualified, Gap, and Needs Owner answer before signing. Pay special attention to questions about MFA, backups, and endpoint protection.

## Answer Library Record

Keep these fields for each approved answer: question topic, approved wording, product scope, evidence and its date, owner, approval date, review date, and events that make the answer out of date. An open finding on the control should trigger a review.

## Related Framework Topics

These are paraphrased. Confirm the wording in the source.

| Topic | Reference |
|---|---|
| Communicating with outside parties about controls | SOC 2 CC2.3 |
| Legal and contractual requirements | ISO 27001:2022 A.5.31, NIST CSF 2.0 GV.OC-03 |
| Customer needs and expectations | NIST CSF 2.0 GV.OC-02 |
| Relationships and service agreements | COBIT 2019 APO08, APO09 |
