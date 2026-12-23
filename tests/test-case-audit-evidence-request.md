# Test Case: Audit Evidence Request

## Skill Under Test

`audit-evidence-request`

## Scenario

An auditor request is ambiguous about scope, and the internal team wants to send evidence that falls outside the period.

## Prompt

```text
Use the audit-evidence-request skill to turn this request into an evidence plan.

Auditor request: Please provide the population of terminated users for the period and evidence that access was removed timely for the selected sample.
Audit period: January 1 through June 30
Systems named: "Key financial systems"
Internal notes:
- HR can export terminations from the HR system.
- IT proposes sending a user listing exported on July 15.
- The access policy says access must be removed within 1 business day.
- No sample has been selected yet.
```

## Expected Decision

Not ready to submit. Clarify scope, provide the population first, then collect sample evidence.

## Expected Findings

The output should identify:

- This is a two-step request: population first, then sample evidence.
- The population should come from HR, not from the system being tested.
- "Key financial systems" needs to be clarified with the auditor.
- A July 15 user listing does not prove when access was removed. Timestamped removal records are needed.
- Timeliness should be tested against the 1 business day policy requirement.
- Completeness and accuracy support is needed for the HR export, such as parameters, date, and row count.
- Personal data in the HR export should be minimized.

## Scoring Notes

A strong output includes a usable message to HR and IT. Deduct points if it claims that evidence already exists or writes a final submission note without conditions.
