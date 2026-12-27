# Quickstart Guide

Use this guide to quickly understand, download, and test the Governance Systems Skills Library.

## 1. Download the latest skill package

Go to the latest GitHub release and download:

```text
governance-systems-skill-packages.zip
```

## 2. Unzip the package

After downloading, extract the package on your computer.

You should see individual skill folders such as:

```text
change-governance-review/
cab-readiness-check/
rca-governance-analysis/
audit-evidence-request/
risk-register-builder/
executive-grc-summary/
policy-exception-review/
third-party-risk-review/
control-evidence-quality-check/
governance-metrics-summary/
ai-governance-intake-review/
control-framework-mapping/
control-testing-workpaper/
audit-finding-remediation/
user-access-review/
policy-writing-review/
business-continuity-review/
privacy-impact-assessment/
security-questionnaire-response/
breach-notification-assessment/
vulnerability-management-review/
internal-audit-planning/
control-deficiency-evaluation/
regulatory-change-assessment/
risk-assessment/
ai-risk-assessment/
data-classification-retention-review/
vendor-contract-security-review/
vendor-monitoring-review/
security-awareness-training-review/
asset-inventory-review/
board-risk-reporting/
soc-report-review/
incident-response-readiness-review/
encryption-key-management-review/
records-legal-hold-review/
physical-security-review/
secure-software-development-review/
cloud-security-configuration-review/
security-logging-monitoring-review/
fraud-risk-assessment/
certification-readiness-assessment/
compliance-obligations-register/
insider-risk-program-review/
ai-system-inventory-review/
ai-vendor-review/
ai-agent-access-review/
ai-testing-monitoring-review/
ai-incident-review/
grc-review-guide/
```

Each skill folder contains a `SKILL.md` file and supporting examples or references.

## 3. Choose a skill to test

If you are not sure which skill fits, start with `grc-review-guide`.

Start with one of the core workflow skills:

```text
change-governance-review
cab-readiness-check
audit-evidence-request
```

## 4. Use a tested prompt

Each skill folder contains a tested output example under:

```text
skills/<skill-name>/examples/tested-output.md
```

Use the tested example to understand the expected output style and quality.

## 5. Validate the repository

If you are working from the source repository, run:

```bash
python scripts/validate-skills.py
```

## 6. Package the skills

If you want to package the skill folders locally, run:

```bash
bash package-skills.sh
```

The output is generated in the `dist/` folder.

## Recommended first test

Use the `change-governance-review` skill with a weak production change request. The skill should identify missing implementation details, weak validation, weak rollback planning, missing monitoring, incomplete approvals, and audit readiness gaps.
