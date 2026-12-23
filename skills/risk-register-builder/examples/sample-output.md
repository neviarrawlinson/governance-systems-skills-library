# Sample Output: Risk Register Builder

### Risk Register Entry

| Field | Entry |
|---|---|
| Risk ID | To be assigned |
| Risk Title | Incomplete rollback planning for production changes |
| Risk Category | Change Management / IT Operations |
| Risk Statement | Because production changes can progress without a complete rollback plan, there is a risk that a failed change cannot be reversed quickly, resulting in extended disruption and audit exposure. |
| Cause | Jira does not block a change when the rollback plan is missing |
| Event | A failed production change cannot be reversed quickly |
| Impact | Longer outages, inconsistent CAB decisions, and weak audit evidence |
| Likelihood | Medium. The gap occurs sometimes, and detection is manual. |
| Impact Rating | High. A failed production change could cause a significant outage. |
| Inherent Risk | High |
| Existing Controls | Manual governance review |
| Control Gaps | No system enforcement. Detection depends on individual reviewers. |
| Mitigation Plan | Make the rollback field required, define rejection criteria, and report exceptions to CAB |
| Risk Owner | Not provided. Change Management owner recommended. |
| Due Date Recommendation | Within 60 days |
| Residual Risk | High today. Target is Medium once enforcement is operating. |
| Status | Open |
| Evidence Needed | Workflow configuration, a test showing a blocked change, and monthly exception reports |

### Plain-English Summary

Some production changes move forward without a clear plan for undoing them. If one of those changes fails, it could take longer to restore service. Reviewers currently catch this by hand, so some cases may be missed.

### Recommended Next Action

Assign a risk owner, then request a Jira change that blocks production changes from reaching CAB without a rollback plan.
