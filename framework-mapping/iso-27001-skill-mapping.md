# ISO 27001 Skill Mapping

This page maps the Governance Systems Skills Library to ISO 27001-aligned governance themes. The mapping is intentionally theme-based because organizations must validate exact control applicability based on their own Statement of Applicability, scope, policies, and audit criteria.

## ISO 27001 Alignment Summary

| Skill | ISO 27001-Aligned Theme | Governance Value |
|---|---|---|
| `change-governance-review` | Change management, operational control, secure change practices | Helps confirm production changes include review, approval, validation, rollback, monitoring, and audit-ready evidence. |
| `cab-readiness-check` | Authorization, segregation of duties, change governance | Supports CAB decision quality by identifying blockers before implementation. |
| `rca-governance-analysis` | Incident learning, corrective action, continual improvement | Strengthens RCA quality by reviewing root cause depth, ownership, timelines, corrective actions, and monitoring gaps. |
| `audit-evidence-request` | Documented information and evidence readiness | Converts audit requests into evidence checklists and owner questions. |
| `risk-register-builder` | Risk identification, risk treatment, ownership | Converts findings and incidents into structured risk register entries. |
| `executive-grc-summary` | Governance accountability and management reporting | Provides leadership with concise status, impact, and action summaries. |
| `policy-exception-review` | Exception handling, risk acceptance, compensating controls | Reviews whether exceptions include rationale, approval, duration, ownership, and evidence. |
| `third-party-risk-review` | Supplier relationship management and data protection | Reviews supplier evidence, data sharing, integrations, security documentation, and approval readiness. |
| `control-evidence-quality-check` | Evidence sufficiency and control operation | Reviews whether evidence demonstrates control operation and traceability. |
| `governance-metrics-summary` | Performance evaluation and management review | Summarizes control gaps, trends, risks, exceptions, and remediation progress. |
| `ai-governance-intake-review` | New technology risk, supplier risk, data protection | Reviews AI tool usage, data handling, vendor evidence, prompt retention, transparency, and approval readiness. |
| `control-framework-mapping` | Control library, Statement of Applicability support | Show which requirements each control meets, how strongly, and what is uncovered. |
| `control-testing-workpaper` | Internal audit, control effectiveness evaluation | Test a control and document a conclusion that another reviewer can repeat. |
| `audit-finding-remediation` | Nonconformity and corrective action | Take a finding from first draft to closure supported by evidence. |
| `user-access-review` | Access rights, privileged access, segregation of duties | Find access to remove or change, and decide whether an access review is reliable. |
| `policy-writing-review` | Information security policies, documented information | Write policies that people can follow and auditors can test. |
| `grc-review-guide` | Risk treatment follow-up, continual improvement | Choose the right review, and keep open findings visible from one review to the next. |
| `business-continuity-review` | ICT readiness for business continuity, backup, redundancy | Show whether a service can be recovered within the time and data loss the business accepts. |
| `privacy-impact-assessment` | Privacy and protection of personal data | Decide whether a use of personal data can go ahead, and what must change first. |
| `security-questionnaire-response` | Contractual requirements, communication with external parties | Give outside parties answers that are truthful and supported by evidence. |
| `breach-notification-assessment` | Contact with authorities, incident response, privacy | Tell the right people about an incident before each deadline. |
| `vulnerability-management-review` | Management of technical vulnerabilities, asset inventory | Fix the most dangerous weaknesses first, and report results that are true. |
| `internal-audit-planning` | Internal audit, independent review | Point audit time at the highest risks, and show the board what is not covered. |
| `control-deficiency-evaluation` | Nonconformity and corrective action | Give a control failure a severity that the facts support. |
| `regulatory-change-assessment` | Legal, statutory, regulatory, and contractual requirements | Turn a new rule into dated work before its deadlines. |
| `risk-assessment` | Risk assessment and treatment | Show which risks are above appetite before a system goes live. |
| `ai-risk-assessment` | Risk assessment, secure development, supplier relationships | Base an AI decision on evidence of performance and on oversight that works. |
| `data-classification-retention-review` | Classification and labeling, protection of records, information deletion | Keep data as long as required, and no longer. |
| `vendor-contract-security-review` | Supplier agreements, cloud services, contractual requirements | Turn security needs into terms that can be enforced. |
| `vendor-monitoring-review` | Monitoring, review, and change management of supplier services | Catch changes in a vendor before the renewal or an incident does. |
| `security-awareness-training-review` | Awareness, education, and training, competence | Show whether training changes what people do, and not only who attended. |
| `asset-inventory-review` | Inventory of assets, return of assets, secure disposal | Make sure that other controls cover every asset that they should. |
| `board-risk-reporting` | Leadership, management review | Give directors the facts and the choices that only they can decide. |
| `soc-report-review` | Monitoring and review of supplier services | Know what a report proves before anyone relies on it. |
| `incident-response-readiness-review` | Incident planning, response, learning, and evidence | Find out before an incident who can decide, and what does not work. |
| `encryption-key-management-review` | Use of cryptography | Make sure that whoever takes the data does not also get the key. |
| `records-legal-hold-review` | Collection of evidence, protection of records | Make sure that the records are kept, and not only that people were told to keep them. |
| `physical-security-review` | Physical perimeters, entry, monitoring, media, and utilities | Find out who can get in, and whether anyone would notice. |
| `secure-software-development-review` | Secure development, security testing, source code access, and test information | Let the records show whether secure development happens, and not the policy. |
| `cloud-security-configuration-review` | Cloud services, configuration, privileged access, networks, and data leakage | Judge the settings on your side of the line, and not the score or the provider's report. |
| `security-logging-monitoring-review` | Logging, monitoring, clock synchronization, and assessing events | Follow each event to a person who acts, and do not stop at the log. |
| `fraud-risk-assessment` | Segregation of duties, contact with authorities, and collection of evidence | Ask what each role could do and hide, and not who is trusted. |
| `certification-readiness-assessment` | Scope, internal audit, management review, and nonconformity | Count from the day a control started, and not from the day it was planned. |
| `compliance-obligations-register` | Legal, statutory, regulatory, and contractual requirements | Look for the missing duty first, then the date, and the color last. |
| `insider-risk-program-review` | Screening, end of employment, data leakage prevention, and monitoring | Apply the same rule to everyone in the role, and judge actions and not traits. |
| `ai-system-inventory-review` | Inventory of assets, legal requirements, and acceptable use | Classify the use and not the product, and look for AI that nobody asked for. |
| `ai-vendor-review` | Supplier relationships and cloud services | An approval from before the AI feature does not cover the AI feature. |
| `ai-agent-access-review` | Access control, privileged access, and logging | An instruction in a prompt is a request. The limit belongs in the account and the system. |
| `ai-testing-monitoring-review` | Security testing, change management, and monitoring | Count the serious cases that were missed before you quote the accuracy. |
| `ai-incident-review` | Incident management and collection of evidence | Fixing the system does not fix the decisions that it already made. |

## Workflow-Based Mapping

### Change Governance

Relevant skills:

- `change-governance-review`
- `cab-readiness-check`
- `audit-evidence-request`
- `control-evidence-quality-check`

These skills support the operational side of change governance by checking whether technology changes are documented, reviewed, approved, tested, validated, monitored, and retained with sufficient evidence.

### Incident and RCA Governance

Relevant skills:

- `rca-governance-analysis`
- `risk-register-builder`
- `executive-grc-summary`

These skills support post-incident learning and governance accountability by linking incident records to root cause analysis, corrective actions, risk register updates, and leadership visibility.

### Supplier and Third-Party Governance

Relevant skills:

- `third-party-risk-review`
- `ai-governance-intake-review`
- `policy-exception-review`

These skills support supplier and third-party review by checking security evidence, privacy documentation, integration risk, data sharing, approvals, exception handling, and ownership.

### Evidence and Audit Readiness

Relevant skills:

- `audit-evidence-request`
- `control-evidence-quality-check`
- `governance-metrics-summary`

These skills support audit readiness by helping practitioners prepare evidence, identify gaps, explain exceptions, and summarize governance performance.

## Recommended Evidence Outputs

| Evidence Output | Supporting Skills |
|---|---|
| Change review note | `change-governance-review`, `cab-readiness-check` |
| CAB decision record | `cab-readiness-check`, `executive-grc-summary` |
| RCA review note | `rca-governance-analysis` |
| Corrective action register | `rca-governance-analysis`, `risk-register-builder` |
| Risk register entry | `risk-register-builder` |
| Audit evidence package | `audit-evidence-request`, `control-evidence-quality-check` |
| Vendor review summary | `third-party-risk-review` |
| AI intake review | `ai-governance-intake-review` |
| Governance metrics report | `governance-metrics-summary` |

## Usage Note

This page does not claim certification coverage. It demonstrates how the skill library supports ISO 27001-style governance operations and audit readiness practices.
