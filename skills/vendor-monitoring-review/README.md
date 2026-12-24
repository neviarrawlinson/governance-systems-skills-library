# Vendor Monitoring Review

## What this skill does

Reviews a vendor after approval. It compares approved use with current use, tests the evidence, and recommends whether to continue, limit, or leave.

## Use this skill when you need to

- Run a yearly or quarterly vendor review.
- Decide on a renewal before the notice date.
- Read a new SOC 2 report or a bridge letter.
- Respond to a vendor incident or a change in use.
- Check whether a vendor monitoring program covers the right vendors.

Use `third-party-risk-review` for a new vendor.

## Main output

A decision, a comparison of approved and current use, an evidence check, service level results, rated issues, renewal dates, and a note for the vendor record.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/monitoring-guide.md`: Tiers, report reading, ratings, calculations, and references.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill relies on the evidence provided. It does not contact or scan a vendor. References were checked in December 2026.
