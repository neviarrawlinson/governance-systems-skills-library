# Risk Register Builder

## Purpose

Converts incidents, findings, issues, process gaps, and control weaknesses into structured risk register entries.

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
- `references/risk-rating-guide.md`: Supporting reference that the skill reads before finalizing.

## Tested Example

A tested output example is available here:

[Production Change Governance Risk Register Entry Tested Output](examples/tested-output.md)

This example shows how the skill converts a production change governance finding into a structured risk register entry with a risk statement, cause, impact, existing controls, control gaps, risk rating rationale, corrective actions, evidence requirements, residual risk, and audit traceability.

## Notes

This skill supports professional judgment. It should be tailored to the organization's policies, control framework, risk methodology, approval workflow, and audit requirements.
