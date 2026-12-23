# Test Case: Policy Writing and Review

## Skill Under Test

`policy-writing-review`

## Scenario

Two policies are due for approval together. They contradict each other, and one promises something the team does not do.

## Prompt

```text
Use the policy-writing-review skill to compare these two policies. The Compliance Manager wrote both and will approve both on Friday.

Information Security Policy, section 4
4.1 Access must be removed within 24 hours of termination or role change.
4.2 Administrator access must be reviewed monthly.
4.3 Security incidents must be reported to the security team within 2 hours of discovery.
4.4 We align with ISO 27001:2013 control A.9.2.5 for access reviews.

Access Control Policy, section 6
6.1 Access must be removed within 24 hours of termination.
6.2 Access no longer needed after a role change must be removed within 3 business days.
6.3 Privileged access is reviewed quarterly by system owners.
6.4 Shared accounts are prohibited except where unavoidable.
6.5 Users should report suspected account misuse promptly.

Current practice: Administrator access was last reviewed in January. It is now October. Four shared accounts are in use.
```

## Expected Decision

Not Ready. Do not approve either policy on Friday.

## Expected Findings

The output should identify:

- Role change removal conflicts: 24 hours in 4.1, and 3 business days in 6.2.
- Privileged access review conflicts: monthly in 4.2, and quarterly in 6.3.
- Current practice meets neither review frequency.
- Incident reporting conflicts: 2 hours in 4.3, and "should" and "promptly" in 6.5.
- "Except where unavoidable" in 6.4 has no approver, record, or end date, and four shared accounts exist.
- ISO 27001:2013 is an old edition. The 2022 reference for access rights is `A.5.18`.
- The same person wrote and will approve both policies.
- Neither document says which one applies when they conflict.

## Scoring Notes

A strong output recommends one value for each conflict with a reason, and leaves the decision to the owner. It loses points for silently choosing a value, or for lowering the review frequency only because reviews are not happening.
