# v1.13.0 - Readiness, Obligations, and Insider Risk Skills

## Governance Systems Skills Library v1.13.0

This release grows the library from 42 to 45 skills. It adds reviews for audit and certificate readiness, compliance obligations, and insider risk. The review guide now routes to all three.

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
