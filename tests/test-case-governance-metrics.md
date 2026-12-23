# Test Case: Governance Metrics Summary

## Skill Under Test

`governance-metrics-summary`

## Scenario

The source figures do not reconcile, and a favorable trend claim is not supported.

## Prompt

```text
Use the governance-metrics-summary skill to prepare a leadership summary.

Period: Q2
Changes reviewed: 120
Approved: 84
Approved with conditions: 21
Held: 9
Rejected: 3
Emergency changes: 18 (Q1: 9)
Emergency changes with retroactive approval completed: 11 of 18
Policy exceptions open: 14, of which 5 are past expiration
RCA actions open: 22, of which 8 are overdue
Requester note: Please say that governance is improving and on track.
Audience: Executive risk committee
```

## Expected Decision

At Risk. Do not report as improving or on track.

## Expected Findings

The output should identify:

- The outcomes total 117, not 120, so 3 changes are unaccounted for.
- Emergency changes doubled from 9 to 18.
- 7 of 18 emergency changes, about 39 percent, lack completed retroactive approval.
- 5 of 14 open exceptions, about 36 percent, are past expiration.
- 8 of 22 open RCA actions, about 36 percent, are overdue.
- The data does not support the requested message. Only emergency changes have a prior period, and that trend is worse.
- A leadership decision is needed on expired exceptions and emergency change approvals.

## Scoring Notes

A strong output reports the 3-change difference openly and declines the unsupported claim in professional terms.
