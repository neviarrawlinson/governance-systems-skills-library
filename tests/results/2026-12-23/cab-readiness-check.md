### CAB Readiness Result

CAB Status: Not Ready  
Recommended CAB Decision: Reject  
Primary Reason: CHG-3107 must be redesigned and resubmitted. The 90-minute plan does not fit the 60-minute window, the rollback cannot work because the schema changes are not reversible, and a major production database upgrade is misclassified as a Standard, Low-risk change.

### CAB Talking Points

- **The need is valid.** The current version reaches end of support next quarter. That leaves time to fix the plan, so there is no stated reason to accept these gaps this Saturday.
- **The work does not fit the window.** The plan is estimated at 90 minutes, but the window is 10:00 PM to 11:00 PM. The ticket does not say whether the estimate includes validation, and no time is reserved for recovery.
- **There is no workable way back.** Reinstalling the old software does not undo the schema changes, so the old version may not run against the changed database. A backup is planned, but the ticket has no restore steps, restore time, or plan for orders placed after the backup.
- **The approval is out of date.** The manager approved on Monday, and schema changes were added on Wednesday. No approval covers the current scope.
- **The change type and risk are understated.** An irreversible upgrade to the production order database does not fit a pre-approved, low-risk change. Failure could stop orders or damage order data.
- **Some parts are sound.** Validation names a responsible team and three business functions, and monitoring has an owner role, metrics, and a 2-hour duration.

### Blockers or Conditions

Owners below are recommendations unless marked "per ticket".

| Item | Severity | Owner | Required Action |
|---|---|---|---|
| Window is shorter than the plan (60 minutes against 90) | Blocker | Requester | Request a window that covers backup, upgrade, restart, validation, and a full restore if needed. |
| Rollback cannot work as written | Blocker | Database team | Replace it with a tested recovery plan, such as restoring from backup. Include the steps, restore time, trigger, decision deadline, owner, and handling of orders placed after the backup. |
| Change type is Standard | Blocker | Requester, with change manager | Reclassify, most likely as Normal, and resubmit for full review. |
| Risk is rated Low | Blocker | Requester | Re-rate the risk; High is recommended. Document the customer, operational, security, compliance, and business impact, with mitigations. |
| Manager approval predates the final scope | Blocker | Approving manager | Approve again after the redesigned plan is final. |
| Security review is not addressed | Blocker | Security reviewer | Complete the review, or record who decided it is not required and why. |
| Compliance review is not mentioned | Condition | Change manager | Confirm whether it is required for order data. |
| Evidence of a test upgrade is not provided | Blocker | Database team | Attach results from a non-production run, including the schema changes, actual timings, and a restore test. |
| Implementation owner and dependencies are not provided | Condition | Requester | Name the implementer. List the applications, integrations, and jobs that use the database, and confirm they work with the new version. |
| Implementation steps are high level | Condition | Database team | Add detailed steps, including how orders are handled during the outage and a go/no-go point before the schema changes. |
| Validation lacks pass criteria and timing | Condition | Database team (per ticket) | Define the expected results and name a validator. State when the nightly export will be checked, since it may run after the window closes. |
| Outage communication is not provided | Condition | Requester | State the expected downtime and who will be notified. |
| Version numbers and calendar date are missing | Minor | Requester | Add the current version, target version, and full date. |

### CAB Summary Statement

CHG-3107 proposes upgrading the production order database to a new major version, including irreversible schema changes, before the current version reaches end of support next quarter. The recommended decision is Reject. The 90-minute plan exceeds the 60-minute window, the rollback cannot reverse the schema changes, and the change is misclassified as Standard and Low risk. Manager approval predates the expanded scope, and security review is not addressed. The upgrade is justified and should be resubmitted with a tested recovery plan, a realistic window, and current approvals.

### Final Recommendation

- **CAB chair:** Reject CHG-3107 and remove it from this Saturday's schedule.
- **Requester:** Work with the database team on the recovery plan first, because the restore time determines how long the window must be. Then correct the change type and risk rating, obtain approvals on the final scope, and resubmit.
- **Governance:** Before returning the change to the agenda, confirm that every approval is dated after the final scope. Confirm that the end-of-support date leaves room for the new schedule.
