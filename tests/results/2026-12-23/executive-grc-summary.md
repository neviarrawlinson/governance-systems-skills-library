# Executive Snapshot: Production Change CHG-2041 (Reporting Service)

### Executive Summary

- **CHG-2041 is not ready to close, and the Reporting Service remains at high risk.** The change went live before its security review was complete.
- **We cannot show that the change worked as intended or could have been safely reversed.** Testing, rollback, and monitoring records are missing or too thin to rely on.
- **Business users, not monitoring, detected a related outage.** A future failure could again affect the business before IT knows about it.
- **The outage could recur.** The root cause analysis says what was wrong (an incorrect configuration value) but not why it happened or was not caught.
- **Leadership needs to assign accountability.** Corrective actions have no named owners or due dates.

### Current Status

Status: **At Risk**  
Primary Risk: Another Reporting Service outage or an adverse audit finding, because control gaps remain open  
Decision Needed: **Yes**

**Decision requested from IT leadership:** Name one accountable executive for remediation, and keep CHG-2041 open until the security review and evidence gaps are resolved. Decision date: Not provided; recommended at the next leadership or change board meeting.

### Key Updates

| Area | Update | Owner | Status |
|---|---|---|---|
| Governance review | Control gaps identified across seven areas | Governance | Gaps identified |
| Risk register | Entry created; remaining risk is high | Not provided | Entry complete; risk open |
| Security review | Pending at deployment; current status not provided | Not provided | Open |
| Testing evidence | Record says only "confirmed working" | Not provided | Open |
| Rollback plan | Record says only "revert if needed" | Not provided | Open |
| Monitoring | No evidence provided | Not provided | Open |
| Root cause analysis | Incomplete; underlying cause not explained | Not provided | Open |
| Corrective actions | No named owners or due dates | Unassigned | Open |

### Risks, Blockers, or Exceptions

- **Security exposure:** The change may have introduced a weakness that has not been assessed.
- **Service disruption:** Without a proven rollback plan and monitoring, another failure could last longer and reach users first.
- **Audit exposure:** Current records would not demonstrate that the change was properly approved, tested, and monitored.
- **Blocker:** Remediation cannot be tracked until each action has an owner and a date.

### Next Actions

Owners and timing in *italics* are recommendations, not commitments.

| Action | Owner | Due Date |
|---|---|---|
| Name an accountable executive and assign action owners | Unassigned; *IT leadership* | Not provided; *next leadership meeting* |
| Complete the security review and report any findings | Unassigned; *Security* | Not provided; *first priority* |
| Confirm monitoring is working and alerts reach IT | Unassigned; *Reporting Service team* | Not provided; *first priority* |
| Document test results and a usable rollback plan | Unassigned; *change owner* | Not provided; *before closure* |
| Complete the root cause analysis | Unassigned; *Reporting Service team* | Not provided; *before closure* |
| Reassess the remaining risk once actions are complete | Unassigned; *risk owner* | Not provided; *after remediation* |

**Not provided, and needed for a full picture:** outage date, duration, and business impact; current security review status; and whether an exception was approved to deploy early. These determine how urgent the response is and whether a policy breach must be reported.
