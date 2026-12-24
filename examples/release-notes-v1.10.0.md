# v1.10.0 - SOC Report, Incident, and Encryption Skills

## Governance Systems Skills Library v1.10.0

This release grows the library from 33 to 36 skills. It adds reviews for vendor SOC reports, incident response readiness, and encryption and key management. The review guide now routes to all three.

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
