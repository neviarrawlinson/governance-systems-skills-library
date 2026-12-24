**No, do not tell the committee that recovery is proven.** The backups can lose up to 4 hours 40 minutes of data, and the business can accept 1 hour. The May test restored only a database, and the platform changed afterward.

### Continuity Decision Summary

Service: Claims Intake, Marlow Mutual  
Mode: Both  
Recovery Capability: **Falls Short**  
Overall Risk: High. It becomes Critical if sign-in and Claims Intake must be restored one after the other, because recovery would then exceed the MTD.  
Recommended Decision: **Reject**  
Primary Reason: The backup design cannot meet the RPO, and the sign-in service cannot be back in time for the RTO. More information would not change either fact.

### Target Comparison

| Measure | Business Need (BIA, March 2026) | Plan States (November 2025) | Design or Test Shows | Result |
|---|---|---|---|---|
| MTD | 8 hours | Not provided | At least 6 hours if sign-in and the database are restored at the same time. At least 9 hours 10 minutes if one follows the other (6:00 + 3:10). | At risk |
| RTO | 4 hours | 4 hours | At least 6 hours, because users need sign-in | **Not met** |
| RPO | 1 hour | 4 hours | 4 hours 40 minutes (4:00 between snapshots + 0:40 to copy) | **Not met.** It also misses the plan's own RPO by 40 minutes. |

These times leave out detection, declaration, application restore, and checks, because none were measured.

### Dependency Check

| Dependency | Needed For | Recovery Commitment | Fits the Service RTO? | Gap |
|---|---|---|---|---|
| Company sign-in service | User access | RTO 6 hours | No | 2 hours longer than the service's own target |
| Document storage vendor | Claim documents | None. The contract has only 99.9% monthly uptime. | Not known | Uptime is not a promise to recover within a set time |

### What the Test Proves

- **Shown:** On May 14, 2026, the database could be restored in the second region in 3 hours 10 minutes, measured from the start of the restore.
- **Not shown:** That the application runs, that users can sign in, how long detection and declaration take, or how much data would be lost.
- **Changed since:** CHG-1184 moved Claims Intake to containers in August 2026. The full recovery steps have not been tested on the new platform.

"Pass" is accurate only for a database restore.

### Gaps and Required Fixes

| Gap | Why It Matters | Required Fix | Owner / Reviewer |
|---|---|---|---|
| **Urgent:** backups are in the production account | One stolen or misused administrator account could delete production and every copy | Keep a copy in a separate account with different administrators, protected from deletion | Recommended: Infrastructure Manager and Security |
| Data loss of 4:40 against 1:00 | Up to 4 hours 40 minutes of claims could be lost | Use frequent log backups or replication, and keep clean older copies | Recommended: Infrastructure Manager |
| Sign-in RTO of 6 hours | Users cannot work until sign-in is back | Shorten the sign-in recovery target, or build an emergency sign-in method | Recommended: owner of the sign-in service |
| The plan and the BIA disagree on RPO | The plan is older, and accepts four times the data loss | Update the plan to the BIA | Director of Claims to approve |
| The test is partial and out of date | It does not cover the current platform | Run a full service test, with the clock starting at the outage | Recommended: Infrastructure Manager |
| No vendor recovery commitment | Claims may open without documents | Ask the vendor for a recovery time, or define a workaround | Recommended: vendor owner |
| S. Varga is both lead and alternate | Recovery depends on one person | Name and train a different alternate | Infrastructure Manager |
| The plan is stored only on the intranet, as far as the records show | It may be unreachable in the outage it is for | Keep a protected copy outside company systems | Recommended: Infrastructure Manager |
| No business approval | The plan was approved by the Infrastructure Manager only | Director of Claims approves the targets and the plan | Director of Claims |

### Statement You Can Use Today

"In May 2026, the Claims Intake database was restored in our second region in 3 hours 10 minutes. We have not shown that the full service can be recovered within its targets, and the current backup design does not meet the business's 1-hour data loss limit. A corrected design and a full test are needed."

### Governance Note

DR plan v3.2 for Claims Intake was reviewed on October 6, 2026, with the May 14 test. Recovery capability: Falls Short. Worst-case data loss is 4 hours 40 minutes against a BIA limit of 1 hour. The sign-in dependency has an RTO of 6 hours against a service RTO of 4 hours. The test covered a database restore only and predates CHG-1184. Backups are not isolated from the production account. The plan is not recommended for approval. No risk acceptance was provided.

### Recommended Next Action

The Infrastructure Manager should create an isolated backup copy now, and then bring the Director of Claims a design that meets the 1-hour RPO.
