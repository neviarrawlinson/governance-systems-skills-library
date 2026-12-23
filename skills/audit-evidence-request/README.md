# Audit Evidence Request

## Purpose

Turns vague audit requests into clear evidence checklists, owner questions, collection steps, and submission-ready response notes.

## When to Use

Use this skill when you need a structured, repeatable governance output instead of an informal review. It is designed for practical GRC work where decisions, evidence, and follow-up actions need to be clear.

## Best Inputs

Provide as much context as possible, including:

- System, process, application, or environment involved.
- Business reason or operational context.
- Known risks, gaps, approvals, owners, or deadlines.
- Current draft documentation, if available.
- Required output format, audience, or decision point.

## Expected Outputs

This skill should produce:

- A clear summary of the issue or request.
- Governance findings.
- Gaps or blockers.
- Required corrections or recommended next actions.
- A polished note or artifact that can be reused in Jira, Confluence, audit workpapers, or leadership communications.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `examples/tested-output.md`: Tested output from a fuller scenario.
- `references/evidence-quality-checklist.md`: Supporting reference that the skill reads before finalizing.

## Tested Example

A tested output example is available here:

[Change Management Audit Evidence Request Tested Output](examples/tested-output.md)

This example shows how the skill evaluates a weak audit evidence package and identifies gaps in approval timing, validation evidence, rollback planning, monitoring evidence, traceability, and submission readiness.

`

## Notes

This skill supports professional judgment. It should be tailored to the organization's policies, control framework, risk methodology, approval workflow, and audit requirements.
