# AI Frameworks and Laws

Checked in December 2026. This area changes often. Confirm the status before you rely on it, and ask counsel whether a law applies.

## NIST AI Risk Management Framework

- **AI RMF 1.0 (January 2023)** is the final version. It is voluntary, and NIST does not certify against it. A claim of "NIST AI RMF certified" has no official meaning.
- **Draft 2.0:** NIST released a draft update on December 9, 2026, under the name SI RMF 2.0. Comments close on February 8, 2027. The draft keeps the four functions and gives more attention to agents. Do not cite it as final.
- **Generative AI Profile, NIST AI 600-1 (July 2024):** actions for 12 risks of generative AI.
- **Cyber AI Profile, NIST IR 8596:** a preliminary draft from December 2025. Check for a later version.

| Function | Asks |
|---|---|
| Govern | Are roles, policy, risk tolerance, and accountability in place? |
| Map | What is the context, who is affected, and what could go wrong? |
| Measure | What do tests show about performance, safety, security, fairness, and explainability? |
| Manage | Are risks treated, watched, and stopped when needed? |

## ISO/IEC 42001:2023

An AI management system standard. An organization can be certified against it. A vendor's certificate covers its management system and the stated scope. It does not show that one product is accurate or fair for your use.

| Topic | Reference |
|---|---|
| AI risk assessment, for the organization | Clauses 6.1.2 and 8.2 |
| AI risk treatment | Clauses 6.1.3 and 8.3 |
| AI system impact assessment, for individuals, groups, and society | Clauses 6.1.4 and 8.4, and Annex A.5 |
| Roles, and reporting of concerns | A.3 |
| Testing, deployment, monitoring, and logs | A.6.2 |
| Data quality and origin | A.7 |
| Information for users, and incidents | A.8 |
| Responsible and intended use | A.9 |
| Suppliers and customers | A.10 |

ISO/IEC 42005:2025 gives guidance on impact assessments. ISO/IEC 23894:2023 gives guidance on AI risk management.

NIST publishes a crosswalk between AI RMF 1.0 and ISO/IEC 42001. In broad terms, Govern matches clauses 5 and 7 and A.2 to A.4, Map matches clause 6.1.4 and A.5, Measure matches clause 9.1 and A.6.2, and Manage matches clauses 6.1.3 and 8.3. The broad match is this library's summary.

## EU AI Act, Regulation (EU) 2024/1689

Amended by Regulation (EU) 2026/1744, in force from July 27, 2026. Dates and articles below were checked in the Official Journal in December 2026.

- High-risk uses listed in Annex III apply from **December 2, 2027**. High-risk AI inside products covered by Annex I applies from **August 2, 2028**. Older sources give August 2026 and August 2027.
- The delay covers the high-risk rules. Other duties have their own dates, and the list of banned practices already applies.
- Annex III covers areas such as biometrics, critical infrastructure, education, employment, access to essential services, law enforcement, migration, and justice. Under essential services, it names public benefits, credit scoring, life and health insurance, and emergency calls.
- **Article 26** gives duties to those who use a high-risk system: follow the instructions, assign capable human oversight, check input data, monitor, keep logs for at least six months, tell workers, and tell people when the system helps to decide about them.
- **Article 27** requires a fundamental rights impact assessment before first use by public bodies, by private providers of public services, and by users of credit scoring and of life and health insurance systems. Critical infrastructure is excluded.

## Colorado

SB 26-189 was signed on May 14, 2026, and replaced the 2024 Colorado AI Act (SB 24-205). Its main duties start on **January 1, 2027**. It covers technology that processes personal data and materially influences a decision about access, eligibility, or pay in education, employment, housing, financial or lending services, insurance, health care, or essential government services and benefits.

- Users of the technology give notice at the point of interaction, explain an adverse decision within 30 days, allow correction and, where commercially reasonable, meaningful human review, and keep records for three years.
- Do not cite the duties of the 2024 act. The attorney general's rules were still in progress in late 2026.

## California

CCPA regulations on automated decision-making and risk assessments apply to businesses that the CCPA covers. See the triggers in `privacy-impact-assessment`.

## Other Law

Laws on discrimination, consumer protection, credit, employment, health, and utilities apply to decisions made with AI, even when they do not mention AI.
