# Sample Output: RCA Governance Analysis

### RCA Governance Review Summary

RCA Quality: Needs Improvement  
Recurrence Risk: High  
Executive Readiness: Not Ready

### Key Observations

- The RCA names a technical cause but does not explain why the configuration error was not caught before release.
- Customer Support detected the issue before monitoring did.
- The change was approved as low risk even though it affected production authentication.

### Gaps Identified

| Gap Area | Finding | Governance Concern | Required Action |
|---|---|---|---|
| Root Cause | Stops at the configuration change that broke token validation | The reason the error reached production is unknown | Explain why testing and review did not catch it |
| Monitoring | Support reported the issue before alerts triggered | Customers acted as the detection control | Define the metric, threshold, and alert route |
| Process | Change rated low risk, and the runbook lacked token validation checks | Risk scoring may understate authentication changes | Review the rating criteria and update the runbook |
| Ownership | No corrective action owners provided | Actions cannot be tracked to closure | Assign a named owner for each action |
| Corrective Actions | No due dates or completion criteria provided | Closure cannot be verified | Add due dates and closure evidence |

### Corrective Action Recommendations

| Action | Owner | Priority | Due Date Recommendation | Evidence Needed |
|---|---|---|---|---|
| Add an alert for token validation failures | Not provided | High | Within 2 weeks | Alert configuration and a test alert |
| Add token validation checks to the runbook and deployment checklist | Not provided | High | Within 2 weeks | Approved runbook and checklist versions |
| Review risk rating criteria for authentication changes | Change Management (recommended) | Medium | Within 30 days | Updated criteria and approval |

### Executive Summary

On May 3, some production users experienced login failures for about 42 minutes after a configuration change. Service was restored by reverting the change. Customer Support reported the problem before monitoring alerts triggered, and the change had been rated low risk. The recurrence risk remains high until monitoring, runbook, and risk rating gaps are assigned and closed.

### Governance Follow-Up Note

RCA returned for revision. Required before closure: explanation of why the error was not caught before release, detection gap analysis, review of the low risk rating, and corrective actions with owners, due dates, and closure evidence.
