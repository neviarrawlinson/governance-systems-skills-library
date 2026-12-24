# v1.6.0 - Continuity, Privacy, and Security Questionnaire Skills

## Governance Systems Skills Library v1.6.0

This release grows the library from 17 to 20 skills. It adds reviews for business continuity, privacy impact, and security questionnaire answers, and the review guide now routes to all three.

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
