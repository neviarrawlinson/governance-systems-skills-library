# Sample Output: Executive GRC Summary

### Executive Summary

- Change governance is operating, but documentation and monitoring gaps are recurring.
- 18 production changes were reviewed this week, and 4 were returned for missing validation plans.
- Two incidents showed the same monitoring gap, which raises the chance that customers notice failures first.
- A new risk was opened because incomplete rollback plans could extend an outage.

### Current Status

Status: At Risk  
Primary Risk: Recurring monitoring and rollback planning gaps  
Decision Needed: Yes. Assign an owner for the recurring monitoring gap.

### Key Updates

| Area | Update | Owner | Status |
|---|---|---|---|
| Production changes | 18 reviewed, 4 returned for missing validation plans | Not provided | Ongoing |
| Emergency changes | 2 approved after manager and technical approval | Not provided | Completed |
| RCA | Repeated monitoring gaps across 2 incidents | Not provided | Open |
| Audit evidence | AWS and Salesforce collection | Not provided | In progress |
| Risk register | 1 entry opened for incomplete rollback planning | Not provided | Open |

### Risks, Blockers, or Exceptions

- Repeated monitoring gaps could delay detection of future incidents.
- Incomplete rollback plans could lengthen recovery from a failed change.
- No owners were provided for open items.

### Next Actions

| Action | Owner | Due Date |
|---|---|---|
| Assign an owner for the recurring monitoring gap | IT leadership (recommended) | Not provided |
| Return incomplete changes until validation plans are added | Governance (recommended) | Ongoing |
| Confirm the audit evidence deadline for AWS and Salesforce | Governance (recommended) | Not provided |
