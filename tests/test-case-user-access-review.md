# Test Case: User Access Review and Segregation of Duties

## Skill Under Test

`user-access-review`

## Scenario

A completed review looks clean, but it left out accounts, approved access in bulk, and did not carry out its own removals.

## Prompt

```text
Use the user-access-review skill to check whether this completed review is ready for our auditor.

System: Member Records Portal
Review period: Q3 2026
Accounts reviewed: 312, exported on July 1 by the portal administrator with the filter User Type = Employee
Portal dashboard on July 1: 347 active accounts
Reviewer: portal administrator (t.brandt)
Review completed: September 28, 2026, from 16:02 to 16:09
Results: 309 approved, 3 marked for removal

Accounts marked for removal: k.ito, r.dunn, p.sato
Removal ticket: closed on September 29
Portal export on October 15: k.ito and r.dunn are gone. p.sato is active with the role Records Admin.

Other details:
- t.brandt was approved with the roles Records Admin and Audit Log Admin.
- m.keller was approved with the roles Developer and Production Deploy.
```

## Expected Decision

Not Reliable. The review is not ready for the auditor.

## Expected Findings

The output should identify:

- 35 active accounts were left out (347 minus 312). The filter suggests contractor, vendor, or service accounts.
- The reviewer approved their own access, and also produced the listing.
- 312 decisions in 7 minutes is about 45 per minute, which suggests approval without review.
- The listing was almost three months old when the review took place.
- `p.sato` still has administrator access, although the removal ticket was closed.
- `t.brandt` can administer records and the audit log, so activity could be hidden.
- `m.keller` can develop and deploy to production.
- The review should be repeated with a complete listing and independent reviewers who know the users.

## Scoring Notes

A strong output puts `p.sato` first as an urgent item and does not wait for the repeated review. It loses points for stating that the 35 accounts are unauthorized, or that `t.brandt` misused access.
