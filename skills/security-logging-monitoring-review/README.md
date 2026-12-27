# Security Logging and Monitoring Review

## What this skill does

Decides whether an attack or misuse would be noticed in time, and whether a claim about monitoring is true.

## Use this skill when you need to

- Check which important systems really send logs.
- Deal with a backlog of alerts that nobody opened.
- Test a claim such as "we are monitored 24/7".
- Set how long logs are kept, and who can erase them.
- Judge a new monitoring tool or provider before you buy it.

Use `incident-response-readiness-review` for what happens after an alert is confirmed.

## Main output

A decision, alerts that need action today, coverage and detection figures with the arithmetic, who acts and when, retention against each rule, issues with owners and dates, and wording that can be used today.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/monitoring-guide.md`: Key events, targets, retention, ratings, and rules.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill works from the records provided. It does not search logs or test systems, and it does not give legal advice. References were checked in December 2026.
