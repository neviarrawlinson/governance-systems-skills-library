# v1.14.0 - AI Governance Skills

## Governance Systems Skills Library v1.14.0

This release grows the library from 45 to 50 skills. It adds reviews for AI inventories, AI vendors, AI agents, AI testing and monitoring, and AI incidents. The review guide now routes to all five.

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
