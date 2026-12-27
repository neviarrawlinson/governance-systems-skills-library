# Fraud Risk Assessment

## What this skill does

Finds where fraud could happen, whether one person could do it and hide it, and what to fix first. It keeps a possible fraud apart from a weak control.

## Use this skill when you need to

- Do a fraud risk assessment of a process or an organization.
- Decide what to do about a red flag or a tip.
- Check whether a hotline would work.
- Test a claim such as "we have no fraud".

Use `user-access-review` for a full list of duty conflicts, and `records-legal-hold-review` to preserve records.

## Main output

A decision, a separate restricted note for anything to refer, schemes rated before and after controls, roles with too many steps, ways to notice, data tests, and actions with owners and dates.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/fraud-guide.md`: Schemes, ratings, red flags, first steps, and rules.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill does not investigate, and it does not decide whether anyone committed fraud. It does not give legal advice. Keep any referral note restricted. References were checked in December 2026.
