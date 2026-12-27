# Certification and Attestation Readiness Assessment

## What this skill does

Decides whether your organization is ready for an outside audit or certificate, whether the promised date can be met, and what you can say to a customer today.

## Use this skill when you need to

- Plan a first SOC 2 report or ISO 27001 certificate.
- Choose Type 1 or Type 2, a window, or a scope.
- Check a readiness score or a gap assessment.
- Test a claim such as "we are SOC 2 compliant".

Use `soc-report-review` for a vendor's report, and `audit-evidence-request` when the auditor's request list has arrived.

## Main output

A decision, a separate answer on the date, the plan compared with what the customer asked for, each control compared with the window, options with one recommended, actions, and wording that can be used today.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/readiness-guide.md`: Ratings, default times, required steps, claims, and the state of each standard.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill does not test controls, and it does not predict an auditor's opinion with certainty. Default times are estimates. References were checked in December 2026.
