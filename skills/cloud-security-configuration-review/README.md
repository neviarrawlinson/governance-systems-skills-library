# Cloud Security Configuration Review

## What this skill does

Decides whether cloud accounts and services are set up safely, and whether a posture score or a claim about them is true.

## Use this skill when you need to

- Read a cloud posture or benchmark report and decide what matters.
- Deal with storage or a database that was open to the public.
- Check a cloud design before it goes live.
- Answer "is our cloud secure?" or "does the provider handle that?"

Use `soc-report-review` for the provider's own report, and `security-logging-monitoring-review` for whether anyone would notice an attack.

## Main output

A decision for each account, what to close today, the score worked out again, who is responsible for what, suppressed findings, issues with owners and dates, and wording that can be used today.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/cloud-guide.md`: Responsibilities, ratings, go-live checks, and rules.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill works from the reports and settings provided. It does not connect to a cloud account, and it does not give legal advice. Never paste a real key into it. References were checked in December 2026.
