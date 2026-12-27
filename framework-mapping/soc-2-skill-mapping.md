# SOC 2 Skill Mapping

This page maps the Governance Systems Skills Library to SOC 2-relevant governance and evidence themes. The mapping is theme-based and should be adapted to the organization's actual controls, Trust Services Criteria, system description, and auditor requests.

## SOC 2 Alignment Summary

| Skill | SOC 2-Relevant Theme | Governance Value |
|---|---|---|
| `change-governance-review` | Change management and system operations | Checks whether changes include approval, testing, rollback, monitoring, and evidence. |
| `cab-readiness-check` | Change approval and pre-deployment governance | Helps determine whether changes are ready for approval or require conditions. |
| `rca-governance-analysis` | Incident response, corrective action, monitoring gaps | Reviews incident documentation, root cause depth, and remediation tracking. |
| `audit-evidence-request` | Evidence collection and audit response | Converts auditor requests into evidence checklists and submission notes. |
| `risk-register-builder` | Risk assessment and mitigation tracking | Converts gaps into risk entries with treatment plans and residual risk. |
| `executive-grc-summary` | Management communication and oversight | Summarizes risks, findings, actions, and governance concerns for leadership. |
| `policy-exception-review` | Exception documentation and risk acceptance | Reviews whether exceptions are approved, time-bound, controlled, and evidenced. |
| `third-party-risk-review` | Vendor management, confidentiality, privacy | Reviews SOC reports, DPA, data flow, access, and third-party risk evidence. |
| `control-evidence-quality-check` | Control evidence quality | Assesses whether evidence is complete, traceable, timely, and relevant. |
| `governance-metrics-summary` | Control monitoring and management review | Turns governance metrics into leadership-ready trends and action items. |
| `ai-governance-intake-review` | AI vendor risk, data processing, confidentiality, privacy | Reviews AI tool intake for data use, vendor due diligence, prompt retention, and approvals. |
| `control-framework-mapping` | Control design and coverage across criteria | Show which requirements each control meets, how strongly, and what is uncovered. |
| `control-testing-workpaper` | Ongoing and separate evaluations of controls | Test a control and document a conclusion that another reviewer can repeat. |
| `audit-finding-remediation` | Reporting and correcting control deficiencies | Take a finding from first draft to closure supported by evidence. |
| `user-access-review` | Logical access, least privilege, segregation of duties | Find access to remove or change, and decide whether an access review is reliable. |
| `policy-writing-review` | Policies and procedures | Write policies that people can follow and auditors can test. |
| `grc-review-guide` | Risk assessment, communication of control deficiencies | Choose the right review, and keep open findings visible from one review to the next. |
| `business-continuity-review` | Availability, backup, recovery testing, disruption risk | Show whether a service can be recovered within the time and data loss the business accepts. |
| `privacy-impact-assessment` | Privacy criteria, when in scope | Decide whether a use of personal data can go ahead, and what must change first. |
| `security-questionnaire-response` | Communication with external parties | Give outside parties answers that are truthful and supported by evidence. |
| `breach-notification-assessment` | Incident response, communication with external parties, privacy when in scope | Tell the right people about an incident before each deadline. |
| `vulnerability-management-review` | Vulnerability detection and monitoring | Fix the most dangerous weaknesses first, and report results that are true. |
| `internal-audit-planning` | Ongoing and separate evaluations of controls | Point audit time at the highest risks, and show the board what is not covered. |
| `control-deficiency-evaluation` | Evaluating and communicating control deficiencies | Give a control failure a severity that the facts support. |
| `regulatory-change-assessment` | Assessing changes that could affect internal control | Turn a new rule into dated work before its deadlines. |
| `risk-assessment` | Identifying and analyzing risks | Show which risks are above appetite before a system goes live. |
| `ai-risk-assessment` | Identifying and analyzing risks, monitoring | Base an AI decision on evidence of performance and on oversight that works. |
| `data-classification-retention-review` | Confidentiality and disposal, privacy when in scope | Keep data as long as required, and no longer. |
| `vendor-contract-security-review` | Vendor risk and agreements | Turn security needs into terms that can be enforced. |
| `vendor-monitoring-review` | Vendor risk and performance | Catch changes in a vendor before the renewal or an incident does. |
| `security-awareness-training-review` | Competence and internal communication | Show whether training changes what people do, and not only who attended. |
| `asset-inventory-review` | Asset inventory for logical access | Make sure that other controls cover every asset that they should. |
| `board-risk-reporting` | Board oversight, communication of internal control matters | Give directors the facts and the choices that only they can decide. |
| `soc-report-review` | Vendor risk | Know what a report proves before anyone relies on it. |
| `incident-response-readiness-review` | Evaluating, responding to, and recovering from incidents | Find out before an incident who can decide, and what does not work. |
| `encryption-key-management-review` | Encryption, keys, and data in transit | Make sure that whoever takes the data does not also get the key. |
| `records-legal-hold-review` | Protection of confidential information, retention | Make sure that the records are kept, and not only that people were told to keep them. |
| `physical-security-review` | Physical access, disposal, environmental protection | Find out who can get in, and whether anyone would notice. |
| `secure-software-development-review` | Change management, detection of new weaknesses | Let the records show whether secure development happens, and not the policy. |
| `cloud-security-configuration-review` | Access, outside threats, and configuration changes | Judge the settings on your side of the line, and not the score or the provider's report. |
| `security-logging-monitoring-review` | Monitoring for anomalies and evaluating events | Follow each event to a person who acts, and do not stop at the log. |
| `fraud-risk-assessment` | Potential for fraud, and segregation of duties | Ask what each role could do and hide, and not who is trusted. |
| `certification-readiness-assessment` | Risk assessment, monitoring, and fixing gaps before the examination | Count from the day a control started, and not from the day it was planned. |
| `compliance-obligations-register` | Communication with outside parties, and compliance objectives | Look for the missing duty first, then the date, and the color last. |
| `insider-risk-program-review` | People and accountability, access removal, and monitoring | Apply the same rule to everyone in the role, and judge actions and not traits. |
| `ai-system-inventory-review` | Identifying and analyzing risks, and system components | Classify the use and not the product, and look for AI that nobody asked for. |
| `ai-vendor-review` | Vendor risk management, confidentiality, and privacy | An approval from before the AI feature does not cover the AI feature. |
| `ai-agent-access-review` | Access control, unauthorized software, and monitoring | An instruction in a prompt is a request. The limit belongs in the account and the system. |
| `ai-testing-monitoring-review` | Monitoring activities, change management, and processing integrity | Count the serious cases that were missed before you quote the accuracy. |
| `ai-incident-review` | Incident evaluation, response, and recovery | Fixing the system does not fix the decisions that it already made. |

## SOC 2 Evidence Themes

### Change Management Evidence

Relevant skills:

- `change-governance-review`
- `cab-readiness-check`
- `audit-evidence-request`
- `control-evidence-quality-check`

Example evidence supported:

- Change ticket
- Approval record
- Testing evidence
- Validation evidence
- Rollback plan
- Post-deployment monitoring evidence
- CAB decision notes
- Exception note, if applicable

### Incident and Corrective Action Evidence

Relevant skills:

- `rca-governance-analysis`
- `risk-register-builder`
- `executive-grc-summary`

Example evidence supported:

- Incident record
- RCA document
- Root cause analysis
- Corrective action tickets
- Monitoring gap analysis
- Risk register entry
- Leadership summary

### Vendor and Data Protection Evidence

Relevant skills:

- `third-party-risk-review`
- `ai-governance-intake-review`
- `policy-exception-review`

Example evidence supported:

- Vendor risk review
- SOC 2 report request
- DPA review questions
- Security questionnaire
- Data flow diagram
- Access control review
- Exception approval record

### Governance Monitoring Evidence

Relevant skills:

- `governance-metrics-summary`
- `executive-grc-summary`
- `control-evidence-quality-check`

Example evidence supported:

- Metrics report
- Control gap trend analysis
- Overdue corrective action report
- Audit evidence readiness summary
- Leadership decision log

## Auditor-Friendly Output Types

| Output Type | Skill |
|---|---|
| Evidence checklist | `audit-evidence-request` |
| Evidence quality assessment | `control-evidence-quality-check` |
| Change governance note | `change-governance-review` |
| CAB readiness decision | `cab-readiness-check` |
| RCA governance review | `rca-governance-analysis` |
| Risk register entry | `risk-register-builder` |
| Vendor risk decision | `third-party-risk-review` |
| AI intake governance decision | `ai-governance-intake-review` |
| Executive risk summary | `executive-grc-summary` |

## Usage Note

This page supports SOC 2 readiness conversations but does not replace the organization's defined control set or auditor guidance.
