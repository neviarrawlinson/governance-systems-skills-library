# Secure Software Development Review

## What this skill does

Decides whether software that you build is safe to release, and whether claims about how you build it are true.

## Use this skill when you need to

- Decide on a release with open security findings and a fixed date.
- Check whether all code is really reviewed and scanned.
- Review a development policy or a build pipeline.
- Answer a customer about SSDF, an SBOM, or secure coding.

Use `vulnerability-management-review` for patches on running systems, and `change-governance-review` for the deployment plan.

## Main output

A release decision with blockers and what lifts them, a practice decision, code review coverage, each part of a claim checked, rules that may apply, and wording that can be used today.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/secure-development-guide.md`: Practices, ratings, metrics, and rules.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill works from the records provided. It does not scan code or test systems, and it does not give legal advice. Never paste a real secret into it. References were checked in December 2026.
