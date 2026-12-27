# Governance Systems Engineering Methodology

Governance Systems Engineering is a workflow-first approach to GRC. It focuses on converting governance expectations into repeatable systems, decision rules, evidence patterns, and operational checkpoints.

## Core Idea

Traditional governance programs often rely on policies, standards, and documentation. Those are necessary, but they do not guarantee that governance happens consistently in daily work.

Governance Systems Engineering asks a different question:

> How do we make the correct governance behavior easier, repeatable, visible, and evidence-producing inside the workflow itself?

## Methodology Flow

```text
Governance Requirement
        ↓
Workflow Decision Point
        ↓
Evidence Requirement
        ↓
Risk / Exception Handling
        ↓
Leadership-Ready Output
        ↓
Audit-Ready Record
```

## 1. Governance Requirement

A governance requirement defines what must happen. Examples include:

- Production changes must be reviewed and approved.
- High-risk vendors must complete security review.
- Audit evidence must show control performance.
- RCA records must identify root cause and corrective actions.
- AI use cases must be reviewed for data, privacy, security, and transparency risk.

## 2. Workflow Decision Point

A workflow decision point defines where governance must intervene. Examples include:

- Before a change moves to CAB approval.
- Before a vendor pilot is approved.
- Before audit evidence is submitted.
- Before an RCA is closed.
- Before an AI tool processes internal data.

## 3. Evidence Requirement

Evidence requirements define what proof must exist. Examples include:

- Approval records with names and timestamps.
- Validation evidence with test steps and results.
- Rollback plans with trigger conditions.
- Monitoring evidence tied to the deployment window.
- Vendor SOC 2 and DPA evidence.
- AI terms confirming prompt and model training restrictions.

## 4. Risk and Exception Handling

Governance must identify what happens when the workflow does not meet the requirement. Examples include:

- Hold the change.
- Approve with conditions.
- Reject the exception request.
- Create a risk register entry.
- Require remediation before audit submission.
- Allow only a non-production pilot.

## 5. Leadership-Ready Output

Governance outputs should be concise, decision-ready, and action-oriented. Leadership usually needs:

- Current status
- Risk posture
- Business impact
- Key gaps
- Required decision
- Owners and due dates
- Next actions

## 6. Audit-Ready Record

Every governance workflow should leave behind a clear record. That record should show:

- What was reviewed
- What was approved or rejected
- Who made the decision
- What evidence supported the decision
- What gaps remained
- What remediation was assigned
- When follow-up is required

## How This Repository Applies the Methodology

Each skill in this repository maps to a real governance workflow:

| Workflow | Skill |
|---|---|
| Change review | `change-governance-review` |
| CAB readiness | `cab-readiness-check` |
| RCA review | `rca-governance-analysis` |
| Audit evidence request | `audit-evidence-request` |
| Risk register documentation | `risk-register-builder` |
| Executive reporting | `executive-grc-summary` |
| Policy exception review | `policy-exception-review` |
| Control and framework mapping | `control-framework-mapping` |
| Control testing and workpapers | `control-testing-workpaper` |
| Audit finding and remediation tracking | `audit-finding-remediation` |
| User access review and segregation of duties | `user-access-review` |
| Policy writing and review | `policy-writing-review` |
| Business continuity and disaster recovery review | `business-continuity-review` |
| Privacy impact assessment | `privacy-impact-assessment` |
| Security questionnaire response | `security-questionnaire-response` |
| Breach notification assessment | `breach-notification-assessment` |
| Vulnerability and patch management review | `vulnerability-management-review` |
| Internal audit planning and scoping | `internal-audit-planning` |
| Control deficiency evaluation | `control-deficiency-evaluation` |
| Regulatory change impact assessment | `regulatory-change-assessment` |
| System and project risk assessment | `risk-assessment` |
| AI risk and impact assessment | `ai-risk-assessment` |
| Data classification, retention, and disposal | `data-classification-retention-review` |
| Vendor contract security review | `vendor-contract-security-review` |
| Ongoing vendor monitoring | `vendor-monitoring-review` |
| Security awareness training review | `security-awareness-training-review` |
| Asset inventory review | `asset-inventory-review` |
| Board risk reporting | `board-risk-reporting` |
| SOC report review | `soc-report-review` |
| Incident response readiness review | `incident-response-readiness-review` |
| Encryption and key management review | `encryption-key-management-review` |
| Records and legal hold review | `records-legal-hold-review` |
| Physical security review | `physical-security-review` |
| Secure software development review | `secure-software-development-review` |
| Cloud security configuration review | `cloud-security-configuration-review` |
| Security logging and monitoring review | `security-logging-monitoring-review` |
| Fraud risk assessment | `fraud-risk-assessment` |
| Certification and attestation readiness assessment | `certification-readiness-assessment` |
| Compliance obligations register and calendar | `compliance-obligations-register` |
| Insider risk program review | `insider-risk-program-review` |
| AI system inventory | `ai-system-inventory-review` |
| AI vendor review | `ai-vendor-review` |
| AI agent access | `ai-agent-access-review` |
| AI testing and monitoring | `ai-testing-monitoring-review` |
| AI incident | `ai-incident-review` |
| Review routing and findings handoff | `grc-review-guide` |
| Vendor intake | `third-party-risk-review` |
| Control evidence review | `control-evidence-quality-check` |
| Metrics reporting | `governance-metrics-summary` |
| AI intake | `ai-governance-intake-review` |

## Design Principles

1. **Workflow first**  
   Start with the operational workflow, not the framework citation.

2. **Evidence by design**  
   Every review should identify the evidence needed to support the control.

3. **Decision clarity**  
   Outputs should clearly state whether something is ready, not ready, approved with conditions, held, or rejected.

4. **Risk traceability**  
   Findings should connect to risk entries, RCA records, audit evidence, and corrective actions.

5. **Leadership usability**  
   Outputs should be readable by executives and actionable by operators.

6. **Audit readiness**  
   The workflow should produce a defensible record without requiring last-minute reconstruction.
