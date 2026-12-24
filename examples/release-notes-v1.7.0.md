# v1.7.0 - Incident, Audit, and Regulatory Skills

## Governance Systems Skills Library v1.7.0

This release grows the library from 20 to 25 skills. It adds reviews for breach notification, vulnerability and patch management, internal audit planning, control deficiency severity, and regulatory change. The review guide now routes to all five.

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
