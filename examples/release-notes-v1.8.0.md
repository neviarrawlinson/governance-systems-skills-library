# v1.8.0 - Risk, Data, and Vendor Skills

## Governance Systems Skills Library v1.8.0

This release grows the library from 25 to 30 skills. It adds reviews for system and project risk, AI risk, data classification and retention, vendor contract security, and ongoing vendor monitoring. The review guide now routes to all five.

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
