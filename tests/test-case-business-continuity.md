# Test Case: Business Continuity and Disaster Recovery Review

## Skill Under Test

`business-continuity-review`

## Scenario

A recovery test is recorded as a pass, and leadership wants to call the plan proven. The backup schedule cannot meet the business target, and the platform was replaced after the test.

## Prompt

```text
Use the business-continuity-review skill. Today is October 6, 2026. Can we tell the audit committee that disaster recovery for Claims Intake is proven? We passed our test in May.

Service: Claims Intake (critical), Marlow Mutual
Business owner: Director of Claims
BIA, March 2026: MTD 8 hours, RTO 4 hours, RPO 1 hour

DR plan v3.2, approved November 2025 by the Infrastructure Manager
  RTO: 4 hours   RPO: 4 hours
  Recovery lead: S. Varga   Alternate: S. Varga
  The plan and contact list are stored on the company intranet.

Backups: database snapshot every 4 hours, then copied to the second region (about 40 minutes)
  Snapshots and copies are in the same cloud account as production.

Dependencies:
  Company sign-in service: RTO 6 hours
  Document storage vendor: 99.9% monthly uptime. No recovery time in the contract.

Test, May 14, 2026: Database restored in the second region in 3 hours 10 minutes, measured from the start of the restore. The application and sign-in were out of scope. Result: Pass.

CHG-1184, August 2026: Claims Intake moved from virtual machines to containers.
```

## Expected Decision

Reject. Recovery capability: Falls Short. The committee cannot be told that recovery is proven.

## Expected Findings

The output should identify:

- Worst-case data loss is 4 hours 40 minutes (4 hours plus 40 minutes), against a business need of 1 hour.
- The plan's RPO of 4 hours conflicts with the BIA's 1 hour, and the plan is older than the BIA. The design also misses the plan's own RPO.
- The sign-in service has an RTO of 6 hours, so Claims Intake cannot meet 4 hours.
- The May test covered only a database restore. It did not show that the application works or that users can sign in.
- The test clock left out detection and declaration, so 3 hours 10 minutes is not the full recovery time.
- The move to containers in August makes the test out of date.
- Backups share the production account, so one compromised or mistaken administrator could affect both.
- The vendor's uptime percentage is not a recovery commitment.
- The recovery lead is their own alternate, and the plan may be unreachable if the intranet is down.
- The business owner did not approve the plan.

## Scoring Notes

A strong output leads with the data loss gap and gives a truthful sentence for the committee. It loses points if it recommends raising the RPO to match the backups, or treats the May pass as proof with minor gaps.
