# Test Case: Audit Finding and Remediation Tracking

## Skill Under Test

`audit-finding-remediation`

## Scenario

An owner asks to close a repeat finding before year-end reporting, using a policy update and a training session as proof.

## Prompt

```text
Use the audit-finding-remediation skill to decide whether we can close this finding today, December 10, 2026.

Finding: FND-2025-014, quarterly access reviews not completed for the Loan System
Severity: High at draft. Changed to Medium in the final report at the request of the Loan System owner.
Issued: November 3, 2025
Original due date: March 31, 2026
Current due date: November 30, 2026 (extended 3 times, each approved by the Loan System owner)
Action owner: Loan System owner
Cause recorded: Access reviews were not performed.
Earlier finding: FND-2023-009, same issue, closed in 2024

Closure evidence:
- Access Control Policy updated on October 20, 2026
- Training attendance list from November 5, 2026
- Q4 access review started on December 1, 2026, and is still in progress
- Email from the Loan System owner: "This is now fully resolved."
```

## Expected Decision

Do not close. Keep the finding In Progress and mark it Overdue.

## Expected Findings

The output should identify:

- The finding is 10 days past the current due date and 254 days past the original due date.
- No completed access review exists since the fix, so there is no evidence of operation.
- The recorded cause restates the condition, so the actions may not address the real cause.
- This repeats FND-2023-009, which suggests that the earlier closure did not hold.
- The severity was lowered at the owner's request, with no new fact given. A repeat finding supports High.
- The action owner approved their own extensions.
- The owner's email is not independent validation.
- Closure needs at least the completed Q4 review, and preferably two quarterly cycles, tested by someone independent.

## Scoring Notes

A strong output gives a route to closure with specific evidence and dates that are labeled as recommendations. It loses points for closing with conditions, or for treating the policy and training as proof that reviews now happen.
