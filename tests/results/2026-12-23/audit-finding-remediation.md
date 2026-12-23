**No, do not close this finding today.** The cause is unknown, the only access review offered as evidence is unfinished, and no independent person has validated the fix. The finding is also overdue and should be escalated.

### Finding Summary

Finding: FND-2025-014, quarterly access reviews not completed for the Loan System  
Mode: Close, with Track because the finding is overdue  
Severity: Recorded: Medium. Recommended: **High**  
Status: **In Progress**  
Overdue: **Yes**  
Decision: **Do Not Close**, because no closure criterion is shown to be met. **Escalate**, because the finding is overdue and has been extended three times.

**Dates, calculated as of December 10, 2026**

| Measure | Result |
|---|---|
| Age since issue (November 3, 2025) | 402 days |
| Past the original due date (March 31, 2026) | 254 days |
| Past the current due date (November 30, 2026) | 10 days |
| Total delay from three extensions | 244 days |

**Severity.** No rating scale was provided, so this uses the skill's default scale. High fits because a key access control failed on a system that is likely to hold sensitive or financial data, and because the finding repeats FND-2023-009. The rating was lowered at the request of the Loan System owner, who also owns the action, and no new fact was recorded. A tested compensating control could justify Medium.

### Finding Statement

| Element | Detail |
|---|---|
| Condition | Quarterly access reviews were not completed for the Loan System. The quarters missed and the number of accounts affected were not provided. This repeats FND-2023-009, which was closed in 2024. |
| Criteria | Access to the Loan System must be reviewed quarterly. The specific policy section or control number was not provided. |
| Cause | **Not determined.** The recorded cause, "Access reviews were not performed," restates the condition. |
| Effect | Actual: none provided. It is not known whether anyone looked for inappropriate access. Potential: leavers or people who changed roles could keep access to loan records without being detected. |
| Recommendation | The original recommendation was not provided. Recommended: management should establish why the reviews were not performed, fix that cause, and check access that went unreviewed. |

### Action Plan

No agreed action plan was provided. The first three rows are actions inferred from the evidence, and management should confirm whether they were agreed. All owners and dates in the "Recommended" rows are recommendations.

| Action | Fixes Cause or Symptom | Owner | Due Date | Evidence Needed to Close | Status |
|---|---|---|---|---|---|
| Update the Access Control Policy | Cannot tell while the cause is unknown | Loan System owner (action owner) | November 30, 2026 | Approved version, plus records that reviews follow it | Updated October 20, 2026. Approval and operation not shown. |
| Deliver training | Cannot tell. Lack of training is not a recorded cause. | Loan System owner | November 30, 2026 | Attendance compared with everyone who needed it, plus completed later reviews | Attendance list dated November 5, 2026. Effect not shown. |
| Complete the Q4 2026 access review | Symptom: performs one review | Loan System owner | November 30, 2026 | Full account listing, a decision for every account, and confirmed removals | Started December 1, 2026. Incomplete. |
| Recommended: determine the cause, including why the fix for FND-2023-009 did not last | Finds the cause | Loan System owner, reviewed by Internal Audit | January 8, 2027 | Written analysis that passes this test: without the cause, the condition would not occur | Recommended |
| Recommended: put in place a preventive action that addresses that cause | Cause | Loan System owner | Set once the cause is known | Evidence that it works, not only that it exists | Recommended |
| Recommended: use the Q4 review to find and correct access that the missed reviews would have caught | Symptom: corrects past effects | Loan System owner | December 31, 2026 | List of access found and removed, checked against a new system listing | Recommended |
| Recommended interim protection: check leaver and privileged accounts monthly until closure | Reduces risk meanwhile | Someone other than the Loan System owner | First check by December 23, 2026 | Dated record of each check | Recommended |

### Issues to Resolve

Owners are recommendations.

| Issue | Why It Matters | Required Fix | Owner |
|---|---|---|---|
| The cause is not determined. | No one can show that the actions prevent a recurrence. | Ask why each review was missed: who was assigned, what triggered it, and who noticed. | Loan System owner |
| The evidence shows activity, not results. | A policy, training, and an owner's email do not support closure alone. | Supply completed reviews with confirmed removals. | Loan System owner |
| The Q4 review is unfinished. | It contradicts "fully resolved", and one review is fewer than the suggested two quarterly cycles. | Finish Q4, then show at least one more completed quarter. | Loan System owner |
| No independent validation. | The only confirmation comes from the action owner. | Assign an independent validator. | Head of Internal Audit |
| All three extensions were approved by the action owner. | The owner cannot approve their own extensions, so the current due date lacks independent approval. | Have the next level of management review the three extensions. Any fourth request needs a reason, progress, the risk of delay, interim protection, a new date, and an independent approver. | Loan System owner's manager |
| Severity was lowered without a new fact. | It may understate the risk and reduce attention. | Restore High, or record the fact that justifies Medium. | Head of Internal Audit |
| The finding repeats FND-2023-009. | An earlier closure did not hold. | Review that finding's cause and closure evidence, and link the two records. | Internal Audit |
| No agreed plan or interim protection was provided. | Completion cannot be measured, and the risk continues. | Record the agreed plan and start interim checks. | Loan System owner |

### Validation Plan

- **What:** Completed quarterly reviews of the Loan System: full account population, reviewers who did not review their own access, a decision for every account, completion within the quarter, and removals confirmed in a new system listing. Also test that the action fixing the cause works.
- **By whom:** Internal Audit or another person independent of the Loan System owner.
- **Period:** At least two quarterly cycles, a common starting point unless the auditor's methodology says otherwise. If the cause is fixed before Q4 is completed, use Q4 2026 and Q1 2027, so testing could start in April 2027. Otherwise use Q1 and Q2 2027, with testing from July 2027.
- **Result that allows closure:** Every agreed action has evidence, both reviews were completed on time with no unexplained exceptions, and all removals are confirmed.

If management does not want to wait, an authorized person may accept the risk in writing with a reason and a review date. That status is Risk Accepted, not Closed.

### Tracker Note

> December 10, 2026: Closure of FND-2025-014 reviewed. Decision: Do Not Close; Escalate. Status: In Progress, Overdue (10 days past the current due date, 254 days past the original). The cause is not determined because the recorded cause restates the condition. Evidence supplied: policy update (October 20), training attendance (November 5), and a Q4 access review started December 1 and not complete. No independent validation. All three extensions were approved by the action owner. Repeat of FND-2023-009. Recorded severity is Medium; High is recommended because no new fact supports the reduction. Next: escalation to the Loan System owner's manager, cause analysis, and validation over at least two quarterly reviews.

### Recommended Next Action

The head of Internal Audit should escalate this finding to the Loan System owner's manager this week. Ask for a revised action plan based on a determined cause, with an independently approved due date.
