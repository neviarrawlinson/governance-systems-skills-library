# AI System Inventory Review

## What this skill does

Checks whether your list of AI systems is complete, puts each use in a tier, and flags the laws that counsel should look at.

## Use this skill when you need to

- Build or check an AI inventory or register.
- Sort AI uses under the EU AI Act and US state laws.
- Find AI that staff or vendors switched on without a review.
- Check a claim such as "none of our AI is high-risk".

Use `ai-governance-intake-review` for one new request, and `asset-inventory-review` for other assets.

## Main output

A decision on the list, uses to pause today, a coverage check, an AI register with tiers, legal flags for counsel, a claim check, and the next reviews.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/ai-classification-guide.md`: Tiers, record fields, sources to compare, and legal dates.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill does not make the legal classification, and it does not give legal advice. References were checked in December 2026.
