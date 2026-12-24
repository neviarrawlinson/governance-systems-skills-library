# Asset Inventory Review

## What this skill does

Tests whether an inventory of devices, software, cloud accounts, and data can be trusted for a stated use. It compares the list with other sources in both directions.

## Use this skill when you need to

- Check a claim that the CMDB or asset inventory is complete.
- Rely on the inventory for patching, scanning, backup, or audit scope.
- Prepare for a rule or standard that asks for an inventory.
- Deal with unknown, lost, or unsupported assets.
- Design a new inventory.

Use `vulnerability-management-review` for patch priorities and patch figures.

## Main output

A decision, a coverage figure with the arithmetic, data quality results, assets that need action now, the effect on other controls, and wording that can be used today.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/inventory-guide.md`: Sources, fields, formulas, ratings, and rules.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill works from the lists and counts provided. It does not scan a network. It does not give legal advice. References were checked in December 2026.
