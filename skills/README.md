# Skill Library

This folder contains Claude-compatible skill packs for Governance Systems Engineering workflows.

## Available skills

| Skill | Category | Purpose |
|---|---|---|
| `grc-review-guide` | Review Routing | Picks the right review for a situation, sets the order when several apply, and carries open findings from one review to the next. |
| `change-governance-review` | Change Governance | Reviews change requests for governance completeness, CAB readiness, risk, rollback, validation, monitoring, approvals, and audit readiness. |
| `cab-readiness-check` | Change Governance | Determines whether a change request is ready for CAB review and decision-making. |
| `rca-governance-analysis` | Incident Governance | Reviews RCA documentation for root cause quality, process gaps, monitoring gaps, ownership, corrective actions, and executive readiness. |
| `audit-evidence-request` | Audit Readiness | Converts audit evidence requests into evidence checklists, owner questions, response plans, and submission guidance. |
| `risk-register-builder` | Risk Management | Converts findings, issues, incidents, and observations into structured risk register entries. |
| `executive-grc-summary` | Executive Reporting | Creates concise executive-ready summaries for governance, risk, compliance, audit, change, RCA, and control updates. |
| `policy-exception-review` | Policy Governance | Reviews policy exception requests for business justification, risk impact, compensating controls, approval requirements, expiration date, ownership, and audit-ready documentation. Use when evaluating exceptions to security, IT, compliance, access, change management, vendor, or data governance policies. |
| `third-party-risk-review` | Vendor Risk | Reviews vendors, SaaS tools, service providers, integrations, and third-party relationships for security, privacy, compliance, operational, data, and business risk. Use when assessing new vendors, renewals, questionnaires, SOC reports, DPAs, contracts, or application intake requests. |
| `control-evidence-quality-check` | Audit Readiness | Evaluates audit evidence for completeness, accuracy, traceability, date coverage, reviewer signoff, control relevance, and submission readiness. Use when reviewing SOC 2, ISO 27001, ITGC, access review, change management, incident, vendor, or policy evidence before submitting to auditors. |
| `governance-metrics-summary` | Governance Reporting | Turns operational governance data into leadership-ready metrics, trends, risks, exceptions, and action-oriented summaries. Use when summarizing CAB metrics, change volume, emergency changes, delayed closures, RCA actions, audit requests, evidence status, policy exceptions, or GRC program health. |
| `ai-governance-intake-review` | AI Governance | Reviews proposed AI tools, models, automations, copilots, data uses, and AI-assisted workflows for governance, risk, privacy, security, compliance, ownership, transparency, and approval readiness. Use when evaluating AI tool intake, AI vendor requests, internal AI workflow proposals, or AI risk reviews. |
| `control-framework-mapping` | Control Mapping | Maps internal controls to SOC 2, ISO 27001:2022, NIST CSF 2.0, NIST SP 800-53, and COBIT 2019, rates each mapping, and lists coverage gaps. |
| `control-testing-workpaper` | Control Assurance | Plans control tests and drafts workpapers covering design, population, samples, exceptions, and conclusions. |
| `audit-finding-remediation` | Issue Management | Writes audit findings, reviews action plans, tracks overdue items, and decides whether evidence supports closure. |
| `user-access-review` | Access Governance | Reviews access listings and completed access reviews for leavers, excess access, ownerless accounts, and segregation of duties conflicts. |
| `policy-writing-review` | Policy Governance | Drafts and reviews policies, standards, and procedures for testable requirements, consistency, ownership, and fit with practice. |
| `business-continuity-review` | Resilience | Reviews continuity and disaster recovery plans and tests, compares recovery targets with what backups, dependencies, and vendors can deliver, and rates what is proven. |
| `privacy-impact-assessment` | Privacy | Screens, drafts, and reviews privacy impact assessments, compares each data use with its purpose and notice, and rates the risk to people. |
| `security-questionnaire-response` | Customer Assurance | Drafts and checks answers to customer, partner, and insurer questionnaires, ties each answer to evidence, and stops untrue answers before they are sent. |
| `breach-notification-assessment` | Incident Governance | Assesses whether an incident triggers notices to regulators, people, customers, or insurers, when each clock started, and when each notice is due. |
| `vulnerability-management-review` | Vulnerability Management | Ranks vulnerabilities by exposure and known exploitation, and checks whether patch compliance figures are supported by the records. |
| `internal-audit-planning` | Internal Audit | Builds and reviews risk-based audit plans and scopes single audits, checking coverage, independence, hours, reliance, and board approval. |
| `control-deficiency-evaluation` | Control Assurance | Evaluates how serious a control failure is, including SOX severity levels, IT general controls, combined deficiencies, and SOC 2 criteria. |
| `regulatory-change-assessment` | Regulatory Compliance | Confirms the status, applicability, dates, and duties of a new or changed rule, compares them with current controls, and builds a dated plan. |
| `risk-assessment` | Risk Governance | Rates the risks of a whole system, process, or project from evidence, compares them with risk appetite, and says what must be treated before go-live. |
| `ai-risk-assessment` | AI Governance | Assesses one AI system or agent in depth with NIST AI RMF and ISO/IEC 42001, testing accuracy claims, results by group, human oversight, and permissions. |
| `data-classification-retention-review` | Data Governance | Sets the sensitivity level of data, ties each retention period to a source and start event, and decides whether data can be destroyed now. |
| `vendor-contract-security-review` | Third-Party Risk | Checks security, privacy, breach notice, audit, liability, and exit terms in a vendor contract, finds conflicts, and proposes wording. |
| `vendor-monitoring-review` | Third-Party Risk | Reviews approved vendors by comparing approved use with current use, testing assurance evidence, incidents, and service levels, and protecting renewal dates. |
| `security-awareness-training-review` | Security Awareness | Checks who should be trained against who was, tests completion and phishing claims, matches content to incidents and roles, and separates attendance from changed behavior. |
| `asset-inventory-review` | Asset Management | Compares an asset inventory with independent sources in both directions, measures coverage, and decides whether patching, audits, and filings can rely on it. |
| `board-risk-reporting` | Executive Reporting | Drafts and checks board risk papers by tracing each figure to a record, showing risks above appetite, and stating the decision that directors must make. |
| `soc-report-review` | Third-Party Risk | Reads a vendor's SOC 1 or SOC 2 report and decides what it supports, for which need and dates, by checking scope, period, exceptions, expected customer controls, and carve-outs. |
| `incident-response-readiness-review` | Incident Response | Checks whether an incident response plan would work under pressure, what an exercise proved, whether notice deadlines are right, and whether earlier findings came back. |
| `encryption-key-management-review` | Data Protection | Checks which threats encryption stops, who can use or delete the keys, whether rotation, algorithms, and certificates hold up, and whether an encryption claim is true. |
| `records-legal-hold-review` | Legal and Records | Decides whether records must be preserved for a dispute, checks whether a legal hold really stops deletion, finds what may be lost, and decides when a hold can end. |
| `physical-security-review` | Physical Security | Compares who can enter a place with who needs to, checks doors, cameras, visitors, keys, and backup power, and tests claims about restricted access. |
| `secure-software-development-review` | Software Security | Decides whether software that you build can be released, and checks claims about code review, scanning, open source parts, secrets, and signing against records. |
| `cloud-security-configuration-review` | Cloud Security | Decides whether cloud accounts are set up safely, checks what a posture score really covers, finds what is open to the public, and separates your tasks from the provider's. |
| `security-logging-monitoring-review` | Security Monitoring | Decides whether an attack would be noticed in time, checks which systems send logs and who acts on alerts, and tests claims about monitoring and log retention. |
| `fraud-risk-assessment` | Fraud Risk | Finds where one person could steal or falsify and hide it, rates fraud schemes before and after controls, and keeps a possible fraud apart from a weak control. |
| `certification-readiness-assessment` | Certification Readiness | Decides whether you are ready for a SOC 2, ISO 27001, or similar audit, compares the plan with what the customer asked for, and tests the promised date and the claims. |
| `compliance-obligations-register` | Compliance Obligations | Builds or checks the list of duties under laws, contracts, insurance, and standards, counts each due date again, and finds duties that are missing, late, or marked done without proof. |
| `insider-risk-program-review` | Insider Risk | Decides whether harm by staff, contractors, or leavers would be prevented and noticed, checks that watching staff is fair and lawful, and keeps a concern about one person restricted. |
| `ai-system-inventory-review` | AI Inventory | Checks whether your list of AI systems is complete, puts each use in a tier, and flags uses that laws such as the EU AI Act may ban or restrict. |
| `ai-vendor-review` | AI Vendors | Checks the AI side of a vendor: whether your data trains models, who supplies the model, what claims and certificates prove, and who pays when the output is wrong. |
| `ai-agent-access-review` | AI Agents | Checks what AI agents and their connectors can read, send, spend, or delete, whose account they use, which steps a person really approves, and how they are stopped. |
| `ai-testing-monitoring-review` | AI Testing | Shows what an AI test really proves, counts the serious cases it missed, checks that the tested version is the one in use, and sets stop points for live use. |
| `ai-incident-review` | AI Incidents | Decides whether an AI system stays off after it caused harm, saves evidence that disappears, counts who was affected, finds the cause, and sets conditions for a restart. |

## Skill folder standard

Each skill folder should include:

```text
SKILL.md
README.md
examples/sample-input.md
examples/sample-output.md
references/checklist.md
```

See the [Skill Authoring Standard](../docs/skill-authoring-standard.md) for the full rules and the template.

## Quality standard

Each skill should produce a practical governance output that can be used in Jira, Confluence, audit workpapers, leadership reporting, or risk documentation.
