# Installation and Usage Guide

This guide explains how to use the Governance Systems Skills Library as a practical Claude-compatible GRC workflow library.

## Purpose

The library is designed to help practitioners apply repeatable governance logic to common GRC workflows, including:

- Change request review
- CAB readiness checks
- RCA quality review
- Audit evidence preparation
- Risk register documentation
- Executive GRC reporting
- Policy exception review
- Third-party risk review
- Control evidence quality review
- Governance metrics reporting
- AI governance intake review

## Skill package structure

Each skill is organized as a folder. The core instruction file is:

```text
SKILL.md
```

A typical skill folder may include:

```text
SKILL.md
README.md
examples/
references/
```

## Using the skills

Use the skill that best matches the workflow you are trying to complete.

| Workflow | Recommended Skill |
|---|---|
| Review a production change request | `change-governance-review` |
| Decide if a change is ready for CAB | `cab-readiness-check` |
| Review an incident RCA | `rca-governance-analysis` |
| Prepare audit evidence response guidance | `audit-evidence-request` |
| Convert a finding into a risk register entry | `risk-register-builder` |
| Summarize governance issues for leadership | `executive-grc-summary` |
| Review a policy exception | `policy-exception-review` |
| Map controls to frameworks | `control-framework-mapping` |
| Test a control and write the workpaper | `control-testing-workpaper` |
| Write, track, or close an audit finding | `audit-finding-remediation` |
| Review user access and segregation of duties | `user-access-review` |
| Write or review a policy | `policy-writing-review` |
| Review a recovery plan or test | `business-continuity-review` |
| Assess the privacy impact of a project | `privacy-impact-assessment` |
| Answer a security questionnaire | `security-questionnaire-response` |
| Work out who to notify after an incident | `breach-notification-assessment` |
| Prioritize vulnerabilities or check patch metrics | `vulnerability-management-review` |
| Plan or scope an internal audit | `internal-audit-planning` |
| Rate how serious a control failure is | `control-deficiency-evaluation` |
| Assess a new law, rule, or standard | `regulatory-change-assessment` |
| Assess the risks of a system or project | `risk-assessment` |
| Assess an AI system or agent in depth | `ai-risk-assessment` |
| Classify data or check retention and disposal | `data-classification-retention-review` |
| Review security terms in a vendor contract | `vendor-contract-security-review` |
| Review a vendor that is already in use | `vendor-monitoring-review` |
| Check or plan security awareness training | `security-awareness-training-review` |
| Check whether an asset inventory is complete | `asset-inventory-review` |
| Write or check a risk report for the board | `board-risk-reporting` |
| Review a SOC 1 or SOC 2 report from a vendor | `soc-report-review` |
| Check an incident response plan or exercise | `incident-response-readiness-review` |
| Check encryption, keys, or certificates | `encryption-key-management-review` |
| Preserve records for a dispute, or check a legal hold | `records-legal-hold-review` |
| Check who can enter a site or server room | `physical-security-review` |
| Decide on a software release, or check secure development | `secure-software-development-review` |
| Check cloud settings, a posture score, or a cloud design | `cloud-security-configuration-review` |
| Check logs, alerts, retention, or a claim about monitoring | `security-logging-monitoring-review` |
| Assess fraud risk, or handle a red flag | `fraud-risk-assessment` |
| Check readiness for SOC 2, ISO 27001, or another outside audit | `certification-readiness-assessment` |
| Build or check a compliance register or calendar | `compliance-obligations-register` |
| Review insider risk, staff monitoring, or a leaver concern | `insider-risk-program-review` |
| Build or check an AI inventory, or sort AI uses by tier | `ai-system-inventory-review` |
| Review an AI vendor, or an AI feature that a vendor adds | `ai-vendor-review` |
| Review what an AI agent or connector can reach and do | `ai-agent-access-review` |
| Judge AI test results, or plan AI testing and monitoring | `ai-testing-monitoring-review` |
| Handle or review an AI incident, or decide on a restart | `ai-incident-review` |
| Choose a review, or carry findings between reviews | `grc-review-guide` |
| Review a SaaS vendor intake | `third-party-risk-review` |
| Check evidence before audit submission | `control-evidence-quality-check` |
| Summarize governance metrics | `governance-metrics-summary` |
| Review an AI use case intake | `ai-governance-intake-review` |

## Recommended usage pattern

1. Select the skill that matches the task.
2. Provide the relevant source material.
3. Ask for a structured output.
4. Review the output for accuracy.
5. Apply professional judgment before using the output in a real governance process.

## Example prompt pattern

```text
Use the [skill-name] skill to review the following [ticket, RCA, evidence request, vendor intake, policy exception, or AI use case].

Evaluate it for governance completeness, risk, approval readiness, audit readiness, ownership, evidence quality, and next actions.

[Paste source material here.]
```

## Important notes

These skills do not replace professional judgment, legal advice, audit advice, regulatory interpretation, management approval, security review, privacy review, or compliance signoff.

They are designed to improve consistency, structure, and completeness in GRC workflows.
