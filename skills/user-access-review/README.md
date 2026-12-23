# User Access Review and Segregation of Duties

## What this skill does

Checks user access listings and completed access reviews for leavers, excess access, ownerless accounts, conflicting duties, and removals that were never confirmed.

## Use this skill when you need to

- Prepare or check a periodic user access review.
- Find segregation of duties conflicts in a role or entitlement export.
- Decide whether a completed review is reliable enough for an audit.
- Follow up on access that reviewers marked for removal.

## Main output

A recommendation for each account that needs action, a conflict table, a judgment on the review's reliability, and a note for the review record.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/sod-conflict-matrix.md`: Common conflicting duties and compensating controls.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Data handling

Access listings contain personal data. Remove columns that the review does not need before you share a listing, and follow your organization's rules for using AI tools.
