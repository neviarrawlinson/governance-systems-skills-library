# v1.5.0 - Six New Skills, Review Guide, and Full Test Coverage

## Governance Systems Skills Library v1.5.0

This release grows the library from 11 to 17 skills. It adds five core GRC skills and a guide that picks the right review, and every skill now has a test case.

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
