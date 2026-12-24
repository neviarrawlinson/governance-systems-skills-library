# v1.11.0 - Records, Physical, and Software Security Skills

## Governance Systems Skills Library v1.11.0

This release grows the library from 36 to 39 skills. It adds reviews for records and legal holds, physical security, and secure software development. The review guide now routes to all three.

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
