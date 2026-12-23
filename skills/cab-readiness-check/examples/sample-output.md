# Sample Output: CAB Readiness Check

### CAB Readiness Result

CAB Status: Not Ready  
Recommended CAB Decision: Hold  
Primary Reason: The rollback plan is missing and Security approval is pending for a production authentication change.

### CAB Talking Points

- The change deploys an authentication patch to the production customer portal.
- Implementation, validation, and monitoring plans are reported as complete, and no freeze window conflict was identified.
- If the patch fails, customers could lose the ability to log in, and there is no documented way to reverse it.

### Blockers or Conditions

| Item | Severity | Owner | Required Action |
|---|---|---|---|
| Rollback plan missing | Blocker | Requester | Document backout steps, trigger, and owner, and confirm whether they were tested |
| Security approval pending | Blocker | Security | Complete the review before the CAB decision |
| Compliance approval marked not required | Minor | Requester | Record the reason it is not required |

### CAB Summary Statement

CHG-1003 deploys an authentication patch to the production customer portal on 2026-05-15 at 8:00 PM PT. The change is on hold until a rollback plan is documented and Security approval is complete.

### Final Recommendation

Return the change to the requester to add the rollback plan, and ask Security to complete its review. Reconsider the change at the next CAB once both blockers are closed.
