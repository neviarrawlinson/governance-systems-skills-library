# Changelog

## v1.14.0 - AI Governance Skills

### Added

- Added the `ai-system-inventory-review` skill.
- Added the `ai-vendor-review` skill.
- Added the `ai-agent-access-review` skill.
- Added the `ai-testing-monitoring-review` skill.
- Added the `ai-incident-review` skill.
- Added an eleventh test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the five new skills, switches off an AI system that did harm before its review, and treats an AI feature that a vendor adds as new.
- Seven existing skills now say when to use the new skills instead.
- The AI governance mapping, the framework reference, and the `ai-governance-reviewer` agent now cover the new skills.
- The website lists all 50 skills.
- The new skills and `grc-review-guide` were run blind against their test cases. The results are recorded in `tests/`.

## v1.13.0 - Readiness, Obligations, and Insider Risk Skills

### Added

- Added the `certification-readiness-assessment` skill.
- Added the `compliance-obligations-register` skill.
- Added the `insider-risk-program-review` skill.
- Added a tenth test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the three new skills, names duties that are late or nearly due as actions for today, and keeps a concern about one person restricted.
- Nine existing skills now say when to use the new skills instead.
- The framework reference now covers insider risk.
- The download button on the website now opens the latest release, and its skill count is current.
- The new skills and `grc-review-guide` were run blind against their test cases. The results are recorded in `tests/`.

## v1.12.0 - Cloud, Monitoring, and Fraud Skills

### Added

- Added the `cloud-security-configuration-review` skill.
- Added the `security-logging-monitoring-review` skill.
- Added the `fraud-risk-assessment` skill.
- Added a ninth test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the three new skills, closes public access to sensitive cloud data before any review, treats a serious unread alert as a possible incident, and keeps a possible fraud restricted.
- Seven existing skills now say when to use the new skills instead.
- The framework reference now covers cloud settings, log protection, and fraud risk.
- `vendor-contract-security-review` now sends a claimed but missing security report to `third-party-risk-review`, and asks whether the vendor may de-identify the data.
- The new skills and `grc-review-guide` were run blind against their test cases, and the ten skills reworded in v1.11.1 were run again. The results are recorded in `tests/`.

## v1.11.1 - Reference Accuracy Check

### Fixed

- Compared the legal and framework references with the official texts where they could be opened, and tightened the wording in 10 guides.
- The federal patch deadlines (CISA BOD 26-04) now state when the directive's clock starts, which differs from this library's default.
- The HIPAA vendor line now states the duty to end a known material breach or end the contract, and the business associate clock includes what it should have known.
- The FTC and New York alternatives to encryption now say that they apply only where encryption is infeasible.
- The two-year pay records now cite 29 CFR 516.6(a)(2) and 1620.32(c).

### Added

- A note on the HIPAA Privacy Rule changes published November 19, 2026, in the vendor contract and training guides.
- Source notes that say which references were read in the official text. ISO, SOC 2, and COBIT were not, because those texts are licensed.

## v1.11.0 - Records, Physical, and Software Security Skills

### Added

- Added the `records-legal-hold-review` skill.
- Added the `physical-security-review` skill.
- Added the `secure-software-development-review` skill.
- Added an eighth test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the three new skills, stops automatic deletion when a legal claim arrives, and gives a live weakness its own action when a release is blocked.
- Six existing skills now say when to use the new skills instead.
- The framework reference now covers evidence preservation, physical access, environmental protection, secure development, and build integrity.
- The new skills and `grc-review-guide` were run blind against their test cases, and the results are recorded in `tests/`.

## v1.10.0 - SOC Report, Incident, and Encryption Skills

### Added

- Added the `soc-report-review` skill.
- Added the `incident-response-readiness-review` skill.
- Added the `encryption-key-management-review` skill.
- Added a seventh test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the three new skills, treats an exposed key as a possible breach first, and keeps live incidents out of the readiness review.
- Six existing skills now say when to use the new skills instead.
- The framework reference now covers encryption, key management, and incident response exercises.
- `scripts/validate-skills.py` no longer mistakes algorithm names such as AES-256 for ticket numbers.
- The new skills and `grc-review-guide` were run blind against their test cases, and the results are recorded in `tests/`.

## v1.9.0 - Training, Asset, and Board Skills

### Added

- Added the `security-awareness-training-review` skill.
- Added the `asset-inventory-review` skill.
- Added the `board-risk-reporting` skill.
- Added a sixth test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the three new skills, checks the asset list before any figure that depends on it, and sends board papers to `board-risk-reporting`.
- Three existing skills now say when to use the new skills instead.
- The framework reference now covers training, asset inventory, and board oversight.
- The new skills and `grc-review-guide` were run blind against their test cases, and the results are recorded in `tests/`.

## v1.8.0 - Risk, Data, and Vendor Skills

### Added

- Added the `risk-assessment` skill.
- Added the `ai-risk-assessment` skill.
- Added the `data-classification-retention-review` skill.
- Added the `vendor-contract-security-review` skill.
- Added the `vendor-monitoring-review` skill.
- Added a fifth test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the five new skills, picks the vendor review by stage, and holds actions that cannot be undone until their review is done.
- Five existing skills now say when to use the new skills instead.
- The framework reference now covers vendor contracts, data classification, and retention.
- The new skills and `grc-review-guide` were run blind against their test cases, and the results are recorded in `tests/`.

## v1.7.0 - Incident, Audit, and Regulatory Skills

### Added

- Added the `breach-notification-assessment` skill.
- Added the `vulnerability-management-review` skill.
- Added the `internal-audit-planning` skill.
- Added the `control-deficiency-evaluation` skill.
- Added the `regulatory-change-assessment` skill.
- Added a fourth test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the five new skills, and starts breach notification work before the RCA is finished.
- Six existing skills now say when to use the new skills instead.
- The framework reference now covers incident notices and regulatory requirements.
- The new skills and `grc-review-guide` were run blind against their test cases, and the results are recorded in `tests/`.

## v1.6.0 - Continuity, Privacy, and Security Questionnaire Skills

### Added

- Added the `business-continuity-review` skill.
- Added the `privacy-impact-assessment` skill.
- Added the `security-questionnaire-response` skill.
- Added a third test case for `grc-review-guide`.

### Changed

- `grc-review-guide` now routes to the three new skills and carries their findings.
- The new skills and `grc-review-guide` were run blind against their test cases, and the results are recorded in `tests/`.
- `third-party-risk-review`, `ai-governance-intake-review`, and `audit-evidence-request` now say when to use the new skills instead.
- The framework reference now covers continuity plans and privacy impact assessments.

## v1.5.0 - Six New Skills, Review Guide, and Full Test Coverage

### Added

- Added a skill template and the Skill Authoring Standard.
- Added test cases for the 6 skills that had none. All skills now have one.
- Added a risk rating guide and an executive summary checklist.
- Added the `control-framework-mapping` skill.
- Added the `control-testing-workpaper` skill.
- Added the `audit-finding-remediation` skill.
- Added the `user-access-review` skill.
- Added the `policy-writing-review` skill.
- Added the `grc-review-guide` skill and the `start-review` command, which choose the right review and carry findings between reviews.

### Changed

- `SKILL.md` files now tell Claude to read their reference files.
- All skills now instruct Claude not to invent facts.
- `governance-metrics-summary` now returns metrics, trends, and exceptions instead of an approval decision.
- Sample outputs now follow each skill's output format.
- Examples now use one fictional ticket format.
- Skills that recommend a decision or rating now define how to choose it, including when to Hold and when to Reject.
- All 17 skills were run against their test cases, and the results are recorded in `tests/`.
- Validation now covers references, sample format, test coverage, catalog entries, and links.

### Fixed

- Fixed broken README links, and moved the audit evidence tested output to its documented location.
- Removed placeholder README files from skill packages.

## v0.4.0 - Advanced governance skills expansion

### Added

- Added `policy-exception-review` skill.
- Added `third-party-risk-review` skill.
- Added `control-evidence-quality-check` skill.
- Added `governance-metrics-summary` skill.
- Added `ai-governance-intake-review` skill.
- Added `skill-catalog.json`.
- Added skill validation script.
- Added GitHub Actions validation workflow.
- Added GitHub Actions packaging workflow.
- Added governance quality checklists and review rubric.
- Added Claude skill testing guide.
- Added maintainer playbook.
- Added GitHub release guide.
- Added project positioning document.
- Added release notes example for v0.4.0.

### Changed

- Updated README to include 11 total skill packs.
- Updated skills index with core and advanced skills.
- Updated package script to package all current skills.
- Refreshed `dist/` packaged skill files.

## 0.2.0

- Added skill directory README.
- Added individual README files for all six skill packs.
- Added sample input and output examples for each skill.
- Added Jira, CAB, Confluence RCA, and audit response examples.
- Added framework mapping references for ISO 27001, SOC 2, NIST CSF, and COBIT.
- Added governance workflow model documentation.
- Added skill packaging guide.
- Updated packaging script to create downloadable zip files under `dist/`.

## 0.1.0

- Initial project structure.
- Added six starter skill packs.
- Added templates, docs, examples, and landing page.
