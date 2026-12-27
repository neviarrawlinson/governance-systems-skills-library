# v1.12.0 - Cloud, Monitoring, and Fraud Skills

## Governance Systems Skills Library v1.12.0

This release grows the library from 39 to 42 skills. It adds reviews for cloud settings, security logging and monitoring, and fraud risk. The review guide now routes to all three.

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
