# Governance Systems Skills Library

![Release](https://img.shields.io/github/v/release/neviarrawlinson/governance-systems-skills-library)
![License](https://img.shields.io/github/license/neviarrawlinson/governance-systems-skills-library)
![Skills](https://img.shields.io/badge/skills-50-teal)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin--ready-blue)
![Validation](https://img.shields.io/badge/validation-passing-brightgreen)
![GRC](https://img.shields.io/badge/GRC-Governance%20Systems%20Engineering-0f766e)

Practical Claude-compatible skill packs for Governance Systems Engineering, change governance, RCA analysis, audit evidence, risk documentation, vendor risk, AI governance intake, and executive GRC reporting.

## Table of Contents

- [Live Demo](#live-demo)
- [Project Preview](#project-preview)
- [Why This Project Exists](#why-this-project-exists)
- [What Makes This Different](#what-makes-this-different)
- [What Are Claude Skills?](#what-are-claude-skills)
- [Who This Is For](#who-this-is-for)
- [Download Skill Packages](#download-skill-packages)
- [Getting Started](#getting-started)
- [Installation Options](#installation-options)
- [Claude Code Plugin Support](#claude-code-plugin-support)
- [Claude Code Plugin Components](#claude-code-plugin-components)
- [Evaluation and Testing Framework](#evaluation-and-testing-framework)
- [Framework Mapping](#framework-mapping)
- [Project Highlights](#project-highlights)
- [Skill Packs](#skill-packs)
- [Potential Use Cases](#potential-use-cases)
- [Tested Skill Output](#tested-skill-output)
- [Methodology](#methodology)
- [Demo and Use Case Resources](#demo-and-use-case-resources)
- [Public Launch and Portfolio Resources](#public-launch-and-portfolio-resources)
- [Repository Structure](#repository-structure)
- [How to Use This Library](#how-to-use-this-library)
- [Validate Skills](#validate-skills)
- [Add a Skill](#add-a-skill)
- [Validate Plugin Readiness](#validate-plugin-readiness)
- [Package Skills](#package-skills)
- [GitHub Actions](#github-actions)
- [Intended Use](#intended-use)
- [Disclaimer](#disclaimer)
- [Current Status](#current-status)
- [Roadmap](#roadmap)
- [License](#license)

## Live Demo

View the project landing page here:

https://neviarrawlinson.github.io/governance-systems-skills-library/

## Project Preview

### Live Landing Page

![Governance Systems Skills Library Landing Page](assets/screenshots/landing-page-hero.png)

### Skill Library Overview

![Skill Library Section](assets/screenshots/skill-library-section.png)

### Tested Output Examples

![Tested Output Section](assets/screenshots/tested-output-section.png)

### Repository Structure

![GitHub Repository Structure](assets/screenshots/github-repo-structure.png)

### Skills Folder Structure

![Skills Folder Structure](assets/screenshots/skills-folder-structure.png)

### Tested Skill Output Example

![Tested Output Example](assets/screenshots/tested-output-example.png)

### Validation Workflow

![Actions Validation Success](assets/screenshots/actions-validation-success.png)

### Release Assets

![Release Assets](assets/screenshots/release-assets.png)

### Architecture and Methodology

![Architecture and Methodology](assets/screenshots/architecture-methodology.png)

## Why This Project Exists

Many governance programs fail because controls live in documents but do not show up consistently in tickets, approvals, evidence, reporting, or operational decisions.

Governance Systems Engineering turns governance expectations into repeatable systems, decision logic, checklists, workflows, skill packs, and audit-ready outputs.

This project was created to demonstrate how GRC work can move beyond static documentation and become a structured, repeatable, AI-assisted governance workflow.

## What Makes This Different

This is not a generic framework reference library. This project is workflow-centered and focuses on the work practitioners actually perform:

- Choosing the right review and carrying findings forward
- Reviewing technology change requests
- Preparing CAB decisions
- Evaluating RCA quality
- Checking audit evidence before submission
- Creating risk register entries
- Reviewing policy exceptions
- Assessing third-party risk
- Summarizing governance metrics
- Reviewing AI use cases before approval
- Mapping controls to frameworks
- Testing controls and tracking findings to closure
- Reviewing user access and segregation of duties
- Writing and reviewing policies
- Checking whether services can really be recovered
- Assessing the privacy impact of new data uses
- Answering customer security questionnaires
- Working out who must be notified about an incident, and by when
- Checking patch priorities and patch compliance figures
- Planning internal audits around risk
- Rating how serious a control failure is
- Turning a new rule into dated actions
- Rating the risks of a system or project before go-live
- Testing whether an AI system or agent is safe enough to use
- Classifying data and deciding when it can be destroyed
- Checking the security terms in vendor contracts
- Reviewing vendors after they are approved
- Checking whether security training reaches people and changes behavior
- Testing whether an asset inventory can be relied on
- Giving a board a true and short account of risk
- Deciding what a vendor SOC report really proves
- Finding out whether an incident response plan would work
- Checking encryption claims and who holds the keys
- Preserving records when a dispute starts
- Finding out who can really enter a server room
- Deciding whether a software release is safe to ship
- Finding what is open to the public in the cloud
- Checking whether anyone would notice an attack
- Finding where one person could commit fraud and hide it
- Finding out whether a promised SOC 2 or ISO 27001 date is real
- Finding the duties that nobody wrote down, before they are late
- Checking whether leavers can take data, and whether staff are watched fairly
- Producing executive-ready GRC summaries

The purpose is to show how governance can be embedded into operational workflows instead of remaining isolated in policy documents.

## What Are Claude Skills?

Claude Skills are reusable instruction packages that help Claude perform a specialized workflow more consistently.

In this project, each skill is designed around a practical GRC workflow such as change review, CAB readiness, RCA analysis, audit evidence review, vendor risk review, policy exception review, AI governance intake, or executive reporting.

Each skill includes a `SKILL.md` file and may also include examples, references, tested outputs, and supporting documentation.

A skill can help standardize:

- What information should be reviewed
- What risks should be identified
- What evidence should be requested
- What decisions should be recommended
- What output format should be produced
- What governance gaps should be escalated

## Who This Is For

This project is designed for:

- GRC analysts and managers
- IT governance teams
- Change management owners
- CAB coordinators
- Audit readiness teams
- ITGC control owners
- Security governance teams
- Vendor risk teams
- AI governance reviewers
- Compliance automation builders
- GRC Engineering practitioners
- Hiring managers evaluating practical GRC engineering ability

## Download Skill Packages

The latest packaged Claude-compatible skill bundle is available from the official GitHub release:

[Download governance-systems-skill-packages.zip](https://github.com/neviarrawlinson/governance-systems-skills-library/releases/tag/v1.14.0)

Current release: **v1.14.0 - AI Governance Skills**

## Getting Started

Use these guides to download, install, test, and apply the skills:

- [Quickstart Guide](docs/quickstart.md)
- [Installation and Usage Guide](docs/installation-and-usage-guide.md)
- [User Guide](docs/user-guide.md)
- [Skill Testing Prompt Library](docs/skill-testing-prompt-library.md)
- [Troubleshooting Guide](docs/troubleshooting-guide.md)
- [Skill Installation Checklist](docs/skill-installation-checklist.md)

For testing and documentation, use the included:

- [Skill Test Log Template](templates/skill-test-log-template.md)

## Installation Options

| Option | Best For | Description |
|---|---|---|
| Download release package | Claude skill users | Download the latest packaged skill bundle from the release page. |
| Use the repo directly | GRC practitioners and reviewers | Browse the skills, tested outputs, examples, and framework mappings directly in GitHub. |
| Claude Code plugin-ready structure | Developers and technical teams | Use the plugin manifest, commands, agents, and validation workflow as a Claude Code-ready toolkit. |
| GitHub Pages site | Recruiters, hiring managers, and portfolio reviewers | Review the live site for a visual overview of the project, skills, demos, and methodology. |

## Claude Code Plugin Support

This repository includes a Claude Code plugin manifest, making the Governance Systems Skills Library plugin-ready for Claude Code.

Plugin metadata:

- [.claude-plugin/plugin.json](.claude-plugin/plugin.json)

Plugin documentation:

- [Claude Code Plugin Installation Guide](docs/claude-code-plugin-installation.md)

The current plugin layer focuses on making the existing GRC skills library discoverable and installable as a Claude Code plugin-ready toolkit.

Current plugin-supported skill areas include:

- Change governance review
- CAB readiness
- RCA governance analysis
- Audit evidence review
- Risk register building
- Executive GRC reporting
- Policy exception review
- Third-party risk review
- Control evidence quality review
- Governance metrics summary
- AI governance intake review
- Control and framework mapping
- Control testing and workpapers
- Audit finding and remediation tracking
- User access review and segregation of duties
- Policy writing and review
- Business continuity and disaster recovery review
- Privacy impact assessment
- Security questionnaire responses
- Breach notification assessment
- Vulnerability and patch management review
- Internal audit planning and scoping
- Control deficiency evaluation
- Regulatory change impact assessment
- System and project risk assessment
- AI risk and impact assessment
- Data classification, retention, and disposal
- Vendor contract security review
- Ongoing vendor monitoring
- Security awareness training review
- Asset inventory review
- Board risk reporting
- SOC report review
- Incident response readiness review
- Encryption and key management review
- Records and legal hold review
- Physical security review
- Secure software development review
- Cloud security configuration review
- Security logging and monitoring review
- Fraud risk assessment
- Certification and attestation readiness assessment
- Compliance obligations register and calendar
- Insider risk program review
- AI system inventory and classification
- AI vendor review
- AI agent access review
- AI testing and monitoring review
- AI incident review
- Review routing and findings handoff

## Claude Code Plugin Components

The plugin expansion adds Claude Code-ready commands and specialized agent instructions to make the Governance Systems Skills Library easier to use in developer and GRC workflow environments.

Plugin components include:

- [Commands](commands/)
- [Agents](agents/)
- [Claude Code Command Guide](docs/claude-code-command-guide.md)
- [Claude Code Agent Guide](docs/claude-code-agent-guide.md)
- [Plugin Component Map](docs/plugin-component-map.md)
- [Plugin Testing Guide](docs/plugin-testing-guide.md)

Included command workflows:

- `start-review`
- `review-change`
- `prepare-cab-summary`
- `assess-vendor`
- `review-ai-intake`
- `summarize-governance-metrics`

Included agent profiles:

- `governance-reviewer`
- `audit-evidence-reviewer`
- `ai-governance-reviewer`
- `third-party-risk-reviewer`

These components extend the project from a skill library into a more complete Claude Code plugin-ready governance toolkit.

## Evaluation and Testing Framework

This repository includes a governance skills evaluation framework to support repeatable testing, scoring, and quality review of skill outputs.

Evaluation resources:

- [Evaluation Framework](tests/README.md)
- [Governance Skills Test Plan](tests/governance-skills-test-plan.md)
- [Evaluation Scorecard](tests/evaluation-scorecard.md)
- [Expected Output Rubric](tests/expected-output-rubric.md)
- [Sample Grader Prompts](tests/sample-grader-prompts.md)
- [Evaluation Methodology](docs/evaluation-methodology.md)
- [Evaluation Results Summary](docs/evaluation-results-summary.md)
- [Evaluation Run Log Template](templates/evaluation-run-log-template.md)

Included test cases:

- [Change Governance Test Case](tests/test-case-change-governance.md)
- [Audit Evidence Test Case](tests/test-case-audit-evidence.md)
- [Third-Party Risk Test Case](tests/test-case-third-party-risk.md)
- [AI Governance Test Case](tests/test-case-ai-governance.md)
- [Executive Summary Test Case](tests/test-case-executive-summary.md)
- [CAB Readiness Test Case](tests/test-case-cab-readiness.md)
- [RCA Governance Test Case](tests/test-case-rca-governance.md)
- [Audit Evidence Request Test Case](tests/test-case-audit-evidence-request.md)
- [Risk Register Test Case](tests/test-case-risk-register.md)
- [Policy Exception Test Case](tests/test-case-policy-exception.md)
- [Governance Metrics Test Case](tests/test-case-governance-metrics.md)
- [Control Framework Mapping Test Case](tests/test-case-control-framework-mapping.md)
- [Control Testing Test Case](tests/test-case-control-testing.md)
- [Audit Finding and Remediation Test Case](tests/test-case-audit-finding-remediation.md)
- [User Access Review Test Case](tests/test-case-user-access-review.md)
- [Policy Writing and Review Test Case](tests/test-case-policy-writing-review.md)
- [Business Continuity Test Case](tests/test-case-business-continuity.md)
- [Privacy Impact Assessment Test Case](tests/test-case-privacy-impact-assessment.md)
- [Security Questionnaire Test Case](tests/test-case-security-questionnaire.md)
- [Breach notification Test Case](tests/test-case-breach-notification.md)
- [Vulnerability management Test Case](tests/test-case-vulnerability-management.md)
- [Internal audit planning Test Case](tests/test-case-internal-audit-planning.md)
- [Control deficiency evaluation Test Case](tests/test-case-control-deficiency.md)
- [Regulatory change Test Case](tests/test-case-regulatory-change.md)
- [Risk assessment Test Case](tests/test-case-risk-assessment.md)
- [AI risk assessment Test Case](tests/test-case-ai-risk-assessment.md)
- [Data classification and retention Test Case](tests/test-case-data-classification-retention.md)
- [Vendor contract security Test Case](tests/test-case-vendor-contract-security.md)
- [Vendor monitoring Test Case](tests/test-case-vendor-monitoring.md)
- [Security awareness training Test Case](tests/test-case-security-awareness-training.md)
- [Asset inventory Test Case](tests/test-case-asset-inventory.md)
- [Board risk reporting Test Case](tests/test-case-board-risk-reporting.md)
- [SOC report Test Case](tests/test-case-soc-report-review.md)
- [Incident response readiness Test Case](tests/test-case-incident-response-readiness.md)
- [Encryption and key management Test Case](tests/test-case-encryption-key-management.md)
- [Records and legal hold Test Case](tests/test-case-records-legal-hold.md)
- [Physical security Test Case](tests/test-case-physical-security.md)
- [Secure software development Test Case](tests/test-case-secure-software-development.md)
- [Cloud security configuration Test Case](tests/test-case-cloud-security-configuration.md)
- [Security logging and monitoring Test Case](tests/test-case-security-logging-monitoring.md)
- [Fraud risk assessment Test Case](tests/test-case-fraud-risk-assessment.md)
- [Certification readiness Test Case](tests/test-case-certification-readiness.md)
- [Compliance obligations Test Case](tests/test-case-compliance-obligations.md)
- [Insider risk program Test Case](tests/test-case-insider-risk-program.md)
- [AI system inventory Test Case](tests/test-case-ai-system-inventory.md)
- [AI vendor review Test Case](tests/test-case-ai-vendor-review.md)
- [AI agent access Test Case](tests/test-case-ai-agent-access.md)
- [AI testing and monitoring Test Case](tests/test-case-ai-testing-monitoring.md)
- [AI incident Test Case](tests/test-case-ai-incident.md)
- [GRC Review Guide Test Case](tests/test-case-review-guide.md)
- [GRC Review Guide Carry Forward Test Case](tests/test-case-review-guide-carry-forward.md)
- [GRC Review Guide Customer Assurance Test Case](tests/test-case-review-guide-customer-assurance.md)
- [GRC Review Guide Incident Obligations Test Case](tests/test-case-review-guide-incident-obligations.md)
- [GRC Review Guide Vendor and AI Test Case](tests/test-case-review-guide-vendor-and-ai.md)
- [GRC Review Guide Board and Assets Test Case](tests/test-case-review-guide-board-and-assets.md)
- [GRC Review Guide Key Exposure and Assurance Test Case](tests/test-case-review-guide-key-exposure.md)
- [GRC Review Guide Dispute and Release Test Case](tests/test-case-review-guide-dispute-and-release.md)
- [GRC Review Guide Cloud and Fraud Test Case](tests/test-case-review-guide-cloud-and-fraud.md)
- [GRC Review Guide Assurance and Insider Risk Test Case](tests/test-case-review-guide-assurance-and-insider.md)
- [GRC Review Guide AI Governance Test Case](tests/test-case-review-guide-ai-governance.md)

The evaluation framework is designed to test whether skill outputs:

- Identify governance gaps
- Produce appropriate recommendations
- Document evidence requirements
- Highlight risk and ownership issues
- Generate leadership-ready or audit-ready outputs
- Align with the expected workflow outcome

## Framework Mapping

This library includes framework mapping documentation to show how each skill supports common governance, risk, compliance, audit, and control objectives.

Framework mapping resources:

- [Skill-to-Framework Matrix](framework-mapping/skill-to-framework-matrix.md)
- [ISO 27001 Skill Mapping](framework-mapping/iso-27001-skill-mapping.md)
- [SOC 2 Skill Mapping](framework-mapping/soc-2-skill-mapping.md)
- [NIST CSF Skill Mapping](framework-mapping/nist-csf-skill-mapping.md)
- [COBIT Skill Mapping](framework-mapping/cobit-skill-mapping.md)
- [AI Governance Skill Mapping](framework-mapping/ai-governance-skill-mapping.md)
- [Framework Mapping Guide](docs/framework-mapping-guide.md)
- [Framework Mapping Coverage Model](docs/framework-mapping-coverage-model.md)

These mappings are intended to show practical alignment, not to replace formal audit, legal, or regulatory interpretation.

## Project Highlights

- **50 Claude-compatible GRC skills** organized as reusable skill folders
- **50 tested output examples** using realistic governance scenarios
- **Claude Code plugin-ready structure** with manifest, commands, and agents
- **Automated validation** through GitHub Actions
- **Automated packaging** for downloadable skill bundles
- **Plugin readiness validation** for Claude Code plugin components
- **Evaluation framework** for testing skill output quality
- **Live GitHub Pages site** for project presentation
- **Framework mapping** for common governance and compliance references
- **Governance quality controls** for release readiness and review

## Skill Packs

| Skill | Category | Purpose |
|---|---|---|
| `grc-review-guide` | Review Routing | Picks the right review for a situation, sets the order when several apply, and carries open findings from one review to the next. |
| `change-governance-review` | Change Governance | Reviews change requests for governance completeness, CAB readiness, risk, rollback, validation, monitoring, approvals, and audit readiness. |
| `cab-readiness-check` | Change Governance | Determines whether a change request is ready for CAB review and decision-making. |
| `rca-governance-analysis` | Incident Governance | Reviews RCA documentation for root cause quality, process gaps, monitoring gaps, ownership, corrective actions, and executive readiness. |
| `audit-evidence-request` | Audit Readiness | Converts audit evidence requests into evidence checklists, owner questions, response plans, and submission guidance. |
| `risk-register-builder` | Risk Management | Converts findings, issues, incidents, and observations into structured risk register entries. |
| `executive-grc-summary` | Executive Reporting | Creates concise executive-ready summaries for governance, risk, compliance, audit, change, RCA, and control updates. |
| `policy-exception-review` | Policy Governance | Reviews policy exception requests for business justification, risk impact, compensating controls, approval requirements, expiration date, ownership, and audit-ready documentation. |
| `third-party-risk-review` | Vendor Risk | Reviews vendors, SaaS tools, service providers, integrations, and third-party relationships for security, privacy, compliance, operational, data, and business risk. |
| `control-evidence-quality-check` | Audit Readiness | Evaluates audit evidence for completeness, accuracy, traceability, date coverage, reviewer signoff, control relevance, and submission readiness. |
| `governance-metrics-summary` | Governance Reporting | Turns operational governance data into leadership-ready metrics, trends, risks, exceptions, and action-oriented summaries. |
| `ai-governance-intake-review` | AI Governance | Reviews proposed AI tools, models, automations, copilots, data uses, and AI-assisted workflows for governance, risk, privacy, security, compliance, ownership, transparency, and approval readiness. |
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

## Potential Use Cases

| Scenario | Relevant Skill |
|---|---|
| Not sure which review to use, or several apply at once | `grc-review-guide` |
| Reviewing a production change before CAB | `change-governance-review` |
| Determining whether a change is ready for CAB | `cab-readiness-check` |
| Reviewing an incomplete RCA | `rca-governance-analysis` |
| Preparing an audit evidence response | `audit-evidence-request` |
| Converting a finding into a risk register entry | `risk-register-builder` |
| Summarizing governance status for leadership | `executive-grc-summary` |
| Reviewing a request to bypass a policy requirement | `policy-exception-review` |
| Assessing a vendor SaaS intake request | `third-party-risk-review` |
| Checking whether control evidence is audit-ready | `control-evidence-quality-check` |
| Turning governance metrics into leadership reporting | `governance-metrics-summary` |
| Reviewing an AI tool or AI-assisted workflow intake | `ai-governance-intake-review` |
| Building a control matrix or adding a framework | `control-framework-mapping` |
| Testing a control and documenting the result | `control-testing-workpaper` |
| Writing, tracking, or closing an audit finding | `audit-finding-remediation` |
| Running or checking a user access review | `user-access-review` |
| Writing, comparing, or approving a policy | `policy-writing-review` |
| Approving a recovery plan or relying on a recovery test | `business-continuity-review` |
| Deciding whether a new use of personal data can go ahead | `privacy-impact-assessment` |
| Answering a customer's security questionnaire | `security-questionnaire-response` |
| Working out who must be told about an incident, and by when | `breach-notification-assessment` |
| Deciding what to patch first, or checking a patch compliance figure | `vulnerability-management-review` |
| Planning next year's audits, or scoping one audit | `internal-audit-planning` |
| Deciding whether a control failure is a material weakness | `control-deficiency-evaluation` |
| Finding out what a new law or rule means for you | `regulatory-change-assessment` |
| Deciding what could go wrong with a system or project before go-live | `risk-assessment` |
| Deciding whether an AI system or agent is safe enough for its use | `ai-risk-assessment` |
| Labeling data, or deciding whether old records can be deleted | `data-classification-retention-review` |
| Checking whether a vendor contract protects you before signature | `vendor-contract-security-review` |
| Deciding whether an approved vendor should continue or renew | `vendor-monitoring-review` |
| Reporting training completion or phishing results, or planning next year's program | `security-awareness-training-review` |
| Deciding whether an asset inventory is complete enough to rely on | `asset-inventory-review` |
| Writing or checking a risk paper for a board or committee | `board-risk-reporting` |
| Deciding whether a vendor SOC report can be relied on | `soc-report-review` |
| Checking an incident response plan, or reporting a tabletop exercise | `incident-response-readiness-review` |
| Checking an encryption claim, or how keys and certificates are managed | `encryption-key-management-review` |
| Responding to a legal claim, or checking whether a legal hold works | `records-legal-hold-review` |
| Checking who can enter a site, or a claim about restricted access | `physical-security-review` |
| Deciding on a software release, or checking a claim about secure coding | `secure-software-development-review` |
| Checking cloud settings, a posture score, or a public storage area | `cloud-security-configuration-review` |
| Checking whether an attack would be noticed, or a claim of 24/7 monitoring | `security-logging-monitoring-review` |
| Assessing fraud risk, or deciding what to do about a red flag or a tip | `fraud-risk-assessment` |
| Planning a SOC 2 or ISO 27001 audit, or checking a promised report date | `certification-readiness-assessment` |
| Building a compliance calendar, or checking a claim that all duties are met | `compliance-obligations-register` |
| Reviewing an insider risk program, a staff monitoring tool, or a leaver who may have copied files | `insider-risk-program-review` |
| Building an AI inventory, or checking a claim that no AI is high-risk | `ai-system-inventory-review` |
| Buying an AI product, or deciding on an AI feature that a vendor switches on | `ai-vendor-review` |
| Connecting an AI agent or a connector, or reviewing what agents can do | `ai-agent-access-review` |
| Judging an AI accuracy claim, or writing an AI test or monitoring plan | `ai-testing-monitoring-review` |
| Handling an AI system that gave wrong or harmful output, or deciding on a restart | `ai-incident-review` |

## Tested Skill Output

The library includes tested output examples using realistic governance scenarios.

- [Production Restart Change Review Tested Output](skills/change-governance-review/examples/tested-output.md)
- [Database Configuration CAB Readiness Tested Output](skills/cab-readiness-check/examples/tested-output.md)
- [Reporting Service Outage RCA Governance Analysis Tested Output](skills/rca-governance-analysis/examples/tested-output.md)
- [Change Management Audit Evidence Request Tested Output](skills/audit-evidence-request/examples/tested-output.md)
- [Production Change Governance Risk Register Entry Tested Output](skills/risk-register-builder/examples/tested-output.md)
- [Executive GRC Summary for Production Change Governance Finding Tested Output](skills/executive-grc-summary/examples/tested-output.md)
- [Temporary Production Change Security Review Exception Tested Output](skills/policy-exception-review/examples/tested-output.md)
- [InsightDash Analytics Third-Party Risk Review Tested Output](skills/third-party-risk-review/examples/tested-output.md)
- [Change Management Control Evidence Quality Check Tested Output](skills/control-evidence-quality-check/examples/tested-output.md)
- [Governance Metrics Leadership Summary Tested Output](skills/governance-metrics-summary/examples/tested-output.md)
- [AI Reporting Assistant Governance Intake Review Tested Output](skills/ai-governance-intake-review/examples/tested-output.md)
- [Control framework mapping Tested Output](tests/results/2026-12-23/control-framework-mapping.md)
- [Control testing Tested Output](tests/results/2026-12-23/control-testing-workpaper.md)
- [Audit finding and remediation Tested Output](tests/results/2026-12-23/audit-finding-remediation.md)
- [User access review Tested Output](tests/results/2026-12-23/user-access-review.md)
- [Policy writing and review Tested Output](tests/results/2026-12-23/policy-writing-review.md)
- [GRC review guide Tested Output](tests/results/2026-12-24/grc-review-guide.md)
- [Business continuity Tested Output](tests/results/2026-12-24/business-continuity-review.md)
- [Privacy impact assessment Tested Output](tests/results/2026-12-24/privacy-impact-assessment.md)
- [Security questionnaire Tested Output](tests/results/2026-12-24/security-questionnaire-response.md)
- [Breach notification Tested Output](tests/results/2026-12-24/breach-notification-assessment.md)
- [Vulnerability management Tested Output](tests/results/2026-12-24/vulnerability-management-review.md)
- [Internal audit planning Tested Output](tests/results/2026-12-24/internal-audit-planning.md)
- [Control deficiency evaluation Tested Output](tests/results/2026-12-24/control-deficiency-evaluation.md)
- [Regulatory change Tested Output](tests/results/2026-12-24/regulatory-change-assessment.md)
- [Risk assessment Tested Output](tests/results/2026-12-24/risk-assessment.md)
- [AI risk assessment Tested Output](tests/results/2026-12-24/ai-risk-assessment.md)
- [Data classification and retention Tested Output](tests/results/2026-12-24/data-classification-retention-review.md)
- [Vendor contract security Tested Output](tests/results/2026-12-24/vendor-contract-security-review.md)
- [Vendor monitoring Tested Output](tests/results/2026-12-24/vendor-monitoring-review.md)
- [Security awareness training Tested Output](tests/results/2026-12-24/security-awareness-training-review.md)
- [Asset inventory Tested Output](tests/results/2026-12-24/asset-inventory-review.md)
- [Board risk reporting Tested Output](tests/results/2026-12-24/board-risk-reporting.md)
- [SOC report Tested Output](tests/results/2026-12-24/soc-report-review.md)
- [Incident response readiness Tested Output](tests/results/2026-12-24/incident-response-readiness-review.md)
- [Encryption and key management Tested Output](tests/results/2026-12-24/encryption-key-management-review.md)
- [Records and legal hold Tested Output](tests/results/2026-12-24/records-legal-hold-review.md)
- [Physical security Tested Output](tests/results/2026-12-24/physical-security-review.md)
- [Secure software development Tested Output](tests/results/2026-12-24/secure-software-development-review.md)
- [Cloud security configuration Tested Output](tests/results/2026-12-27/cloud-security-configuration-review.md)
- [Security logging and monitoring Tested Output](tests/results/2026-12-27/security-logging-monitoring-review.md)
- [Fraud risk assessment Tested Output](tests/results/2026-12-27/fraud-risk-assessment.md)
- [Certification readiness Tested Output](tests/results/2026-12-27/certification-readiness-assessment.md)
- [Compliance obligations Tested Output](tests/results/2026-12-27/compliance-obligations-register.md)
- [Insider risk program Tested Output](tests/results/2026-12-27/insider-risk-program-review.md)
- [AI system inventory Tested Output](tests/results/2026-12-27/ai-system-inventory-review.md)
- [AI vendor review Tested Output](tests/results/2026-12-27/ai-vendor-review.md)
- [AI agent access Tested Output](tests/results/2026-12-27/ai-agent-access-review.md)
- [AI testing and monitoring Tested Output](tests/results/2026-12-27/ai-testing-monitoring-review.md)
- [AI incident Tested Output](tests/results/2026-12-27/ai-incident-review.md)

These examples demonstrate how the skills identify governance gaps in implementation planning, validation, rollback, monitoring, approvals, risk documentation, CAB readiness, root cause quality, corrective action ownership, change governance linkage, evidence quality, traceability, audit submission readiness, risk register documentation, executive reporting, policy exception review, compensating controls, risk acceptance, vendor due diligence, data protection, third-party risk review, control evidence quality, governance metrics, trend analysis, leadership reporting, AI governance, prompt retention, model training risk, transparency, and approval readiness.

## Methodology

The library follows a Governance Systems Engineering model:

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

Read more:

- [Governance Systems Engineering Methodology](docs/governance-systems-engineering-methodology.md)
- [Project Architecture](docs/architecture.md)
- [Skill Output Index](docs/skill-output-index.md)
- [Portfolio Positioning Notes](docs/portfolio-positioning-notes.md)

## Demo and Use Case Resources

This project includes demo resources to show how the skills can be applied across practical governance scenarios.

Demo and use case resources:

- [Demo Walkthrough](docs/demo-walkthrough.md)
- [Use Case Library](docs/use-case-library.md)
- [Recruiter Demo Guide](docs/recruiter-demo-guide.md)
- [Hiring Manager Summary](docs/hiring-manager-summary.md)
- [End-to-End Change Governance Demo](examples/end-to-end-change-governance-demo.md)
- [End-to-End Audit Evidence Demo](examples/end-to-end-audit-evidence-demo.md)
- [End-to-End AI Governance Demo](examples/end-to-end-ai-governance-demo.md)
- [End-to-End Third-Party Risk Demo](examples/end-to-end-third-party-risk-demo.md)
- [Demo Evaluation Scorecard](templates/demo-evaluation-scorecard.md)

These resources are designed to help demonstrate how the library supports real GRC workflows from intake through review, evidence, risk documentation, leadership reporting, and audit-ready output.

## Public Launch and Portfolio Resources

This project includes resources to support public launch, portfolio integration, interviews, and professional positioning.

Launch and portfolio resources:

- [Project Case Study](docs/project-case-study.md)
- [Portfolio Positioning Notes](docs/portfolio-positioning-notes.md)
- [Portfolio Proof Checklist](docs/portfolio-proof-checklist.md)
- [LinkedIn v1 Announcement](docs/linkedin-v1-announcement.md)
- [GitHub About Section](docs/github-about-section.md)

These resources are designed to help explain the project as a Governance Systems Engineering portfolio asset for GRC, audit readiness, risk management, AI governance, and operational governance roles.

## Repository Structure

```text
.claude-plugin/          Claude Code plugin manifest
.github/workflows/       GitHub Actions workflows
agents/                  Claude Code-ready agent profiles
assets/screenshots/      Project screenshots for README and portfolio use
commands/                Claude Code-ready command workflows
dist/                    Packaged skill zip files
docs/                    Project documentation and guides
examples/                Sample inputs, outputs, release notes, and workflow examples
framework-mapping/       Governance workflow mappings to common frameworks
governance-quality/      Skill quality controls and release checklists
scripts/                 Validation scripts
site/                    GitHub Pages source copy
skills/                  Claude-compatible skill folders
templates/               Reusable governance templates
tests/                   Evaluation framework, test cases, scorecards, and rubrics
```

## How to Use This Library

You can use this repository in four ways:

1. **As a Claude Skills library**  
   Download the packaged skill bundle from the latest release and use the relevant skill files in Claude.

2. **As a Claude Code plugin-ready toolkit**  
   Use the plugin manifest, commands, agents, and skills structure as the foundation for Claude Code workflows.

3. **As a GRC workflow reference library**  
   Review the skill instructions, examples, templates, test cases, and framework mappings to understand how governance workflows can be structured.

4. **As a Governance Systems Engineering portfolio project**  
   Use the repository structure, tested outputs, validation workflows, release packaging, and evaluation framework to demonstrate applied GRC engineering capability.

## Validate Skills

Run:

```bash
python scripts/validate-skills.py
```

The validation script checks each skill against the [Skill Authoring Standard](docs/skill-authoring-standard.md), including structure, sample format, references, test coverage, catalog entries, and links.

## Add a Skill

Copy [templates/skill-template/](templates/skill-template/) and follow the [Skill Authoring Standard](docs/skill-authoring-standard.md).

## Validate Plugin Readiness

Run:

```bash
python scripts/validate-plugin.py
```

The plugin validation script checks whether the Claude Code plugin-ready components are present, including the plugin manifest, skills, commands, agents, and supporting documentation.

## Package Skills

Run:

```bash
bash package-skills.sh
```

Packages are generated in the `dist/` folder.

## GitHub Actions

This repository includes GitHub Actions workflows for:

- Validating skill structure
- Validating plugin readiness
- Packaging skill zip files
- Supporting repeatable release readiness

## Intended Use

These skills are designed to help practitioners produce clearer and more consistent governance outputs.

They do not replace professional judgment, legal advice, audit advice, regulatory interpretation, or management approval.

## Disclaimer

This project is for educational, portfolio, and workflow demonstration purposes.

It does not replace legal advice, audit advice, regulatory interpretation, organizational approval processes, or professional judgment. Users are responsible for validating outputs against their own policies, controls, risk appetite, compliance obligations, and governance requirements.

## Current Status

Current project phase: **Plugin Validation and Evaluation Framework**

Completed:

- Core skill library structure
- GitHub Pages landing page
- Interactive demo site
- Initial GRC workflow skills
- Advanced governance skills
- Claude Code plugin manifest
- Claude Code-ready commands
- Claude Code-ready agents
- Skill catalog
- Framework mapping folder
- Governance quality controls
- Evaluation and testing framework
- Automated skill validation workflow
- Automated plugin readiness validation workflow
- Automated packaging workflow
- Official GitHub releases
- Tested skill output examples for all 50 skills
- Public launch and portfolio documentation
- Demo and use case resources

## Roadmap

Planned future improvements:

- Add scenario pack expansion
- Add benchmark-style evaluation results
- Add baseline comparison documentation
- Add more Jira and Confluence workflow examples
- Add release governance examples
- Expand team adoption documentation
- Add community feedback log after public launch
- Add downloadable individual skill buttons to the live site
- Improve plugin marketplace readiness documentation
- Continue expanding Governance Systems Engineering use cases

## License

MIT License.
