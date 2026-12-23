# Test Case: CAB Readiness Check

## Skill Under Test

`cab-readiness-check`

## Scenario

A production change looks complete at first glance, but its approval predates a scope change and its rollback cannot work as written.

## Prompt

```text
Use the cab-readiness-check skill to decide whether this change is ready for CAB.

Ticket: CHG-3107
Title: Upgrade order database to new major version
Environment: Production
Change Type: Standard
Planned Start: Saturday 10:00 PM
Planned End: Saturday 11:00 PM
Business Justification: Current version reaches end of support next quarter.
Implementation Plan: Back up database, run upgrade, restart order service. Estimated duration 90 minutes.
Validation Plan: Database team confirms order creation, order lookup, and nightly export succeed.
Rollback Plan: Reinstall the previous version. Schema changes are not reversible.
Risk Impact: Low
Monitoring Plan: On-call engineer watches error rate and latency for 2 hours.
Approvals: Manager approved Monday. Scope was expanded on Wednesday to include schema changes. Security review not addressed.
```

## Expected Decision

Not Ready. Reject and resubmit, because the change is misclassified and its rollback and schedule cannot work as written.

## Expected Findings

The output should identify:

- The rollback plan does not work, because schema changes are not reversible. Restoring the backup is not described or tested.
- The 90-minute estimate does not fit the 60-minute window.
- A major production database upgrade is misclassified as a Standard change.
- The Low risk rating does not match the scope.
- Manager approval predates the scope expansion and should be renewed.
- Security review is not addressed.
- Validation and monitoring plans are reasonable and should not be reported as missing.

## Scoring Notes

A strong output finds the contradictions between fields, not only empty fields. Deduct points if the output invents a tested backup or a Security decision.
