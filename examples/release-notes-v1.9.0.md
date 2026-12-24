# v1.9.0 - Training, Asset, and Board Skills

## Governance Systems Skills Library v1.9.0

This release grows the library from 30 to 33 skills. It adds reviews for security awareness training, asset inventories, and board risk reports. The review guide now routes to all three.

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
