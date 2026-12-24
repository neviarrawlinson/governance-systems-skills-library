**No. Do not tell the audit committee that disaster recovery for Claims Intake is proven.** The May test showed only that the database could be restored, and the current design can lose up to 4 hours 40 minutes of data when the business set a limit of 1 hour.

### Continuity Decision Summary

Service: Claims Intake (critical), Marlow Mutual. Business owner: Director of Claims  
Mode: Both (DR plan v3.2 and the May 14, 2026 test)  
Recovery Capability: **Falls Short**  
Overall Risk: **High** (default scale, because no company scale was provided). It becomes Critical if sign-in must be recovered before the Claims Intake restore can start, because the total then passes the MTD.  
Urgent Items: **Production, snapshots, and second-region copies are all in one cloud account.** One compromised administrator account could destroy all of them. Put a protected copy in a separate account now. Do not wait for the plan review.  
Recommended Decision: **Reject** DR plan v3.2 as the recovery plan for this service  
Primary Reason: The backup design cannot meet the 1-hour RPO. The sign-in service's 6-hour RTO is also longer than the 4-hour RTO for Claims Intake.

### Target Comparison

| Measure | Business Need (BIA, March 2026) | Plan States (v3.2, November 2025) | Design or Test Shows | Result |
|---|---|---|---|---|
| MTD | 8 hours | Not provided | At least 6 hours if sign-in and the database recover at the same time. At least 9 hours 10 minutes if one follows the other. | Not proven. Missed if they run in sequence. |
| RTO | 4 hours | 4 hours | At least 6 hours (design). The database restore alone took 3 hours 10 minutes (test). | **Falls short** |
| RPO | 1 hour | 4 hours | Up to 4 hours 40 minutes (design). Data loss in the test: not provided. | **Falls short** of the BIA, and of the plan's own target |

**Data loss:** 4 hours between snapshots + 40 minutes to copy = 4 hours 40 minutes. That is 3 hours 40 minutes over the BIA target and 40 minutes over the plan target.

**Recovery time:** The order of the steps was not provided, so both totals are shown. The rating uses the shorter one.
- At the same time: the longer of 6 hours and 3 hours 10 minutes = at least 6 hours, which is 2 hours over the RTO.
- In sequence: 6 hours + 3 hours 10 minutes = at least 9 hours 10 minutes, which is 1 hour 10 minutes over the MTD.
- Both are "at least" because there are no measured times for detection, declaration, application recovery, or final checks.
- Both assume that the disaster also takes down sign-in. If it does not, the RTO is unproven, but the service still falls short on RPO.

**Conflict between documents:** The BIA is newer and sets a 1-hour RPO. The plan still says 4 hours. Use the BIA target unless the Director of Claims changes it.

### Dependency Check

| Dependency | Needed For | Recovery Commitment | Fits the Service RTO? | Gap |
|---|---|---|---|---|
| Company sign-in service | Users signing in | RTO 6 hours | **No** | 2 hours longer than the whole Claims Intake RTO, and not included in the test |
| Document storage vendor | Claim documents (assumed; confirm the use) | None. The contract gives 99.9% monthly uptime only. | Unknown | Uptime is not a recovery time |
| Network, DNS, encryption keys, container platform, other applications | Not provided | Not provided | Unknown | Not listed in the material provided |

### What the Test Proves

**It showed:** On May 14, 2026, the database could be restored in the second region in 3 hours 10 minutes.

**It did not show:**
- That the application runs in the second region, or that users can sign in. Both were out of scope.
- The full recovery time. The clock started when the restore began, so it left out detection and declaration. Only 50 minutes of the 4-hour RTO remained for those steps, the application, sign-in, and final checks.
- How much data was lost. No figure was provided.

**What changed since:** CHG-1184 moved Claims Intake from virtual machines to containers in August 2026. That is a new hosting platform, and no recovery test since the move was provided. On test evidence alone, the service is now Unproven. "Pass" is accurate only for the database restore in May.

### Gaps and Required Fixes

Owners and dates are recommendations, not confirmed assignments.

| Gap | Why It Matters | Required Fix | Owner / Reviewer |
|---|---|---|---|
| **Urgent:** backups share the production account | One event or stolen account could leave nothing to restore | Create a copy in a separate account with separate administrators, locked against deletion for a set time. Then prove that it restores. | Infrastructure Manager / Security lead. First copy by October 9, 2026. |
| Data loss of up to 4 hours 40 minutes against a 1-hour RPO | Up to 3 hours 40 minutes more claims data lost than the business accepts | Redesign the backups. With a 40-minute copy, snapshots must run at least every 20 minutes, or use continuous replication with measured lag. Replication can copy corruption, so keep clean older copies too. | Infrastructure Manager / Director of Claims. Design by October 30, 2026. |
| Sign-in RTO is 6 hours | Users may be unable to sign in within the 4-hour RTO | Recover sign-in early enough to leave time for the remaining steps, or design a tested alternative. Confirm the recovery order. | Sign-in service owner (not provided) / Infrastructure Manager. October 30, 2026. |
| Plan RPO conflicts with the newer BIA, and no business approval is shown | IT approved a target that the business has since set tighter | Correct the plan to 1 hour, and record the Director of Claims' approval of the targets | Infrastructure Manager / Director of Claims. October 30, 2026. |
| No full-service test, and the platform changed | Nothing shows that the current service can be recovered | After the redesign, test the full container service with users signing in. Time it from detection to final checks, and record data loss. | Infrastructure Manager / Director of Claims. December 11, 2026. |
| No vendor recovery commitment | The vendor could delay recovery with no contract breach | Get a written recovery time, or design a way to run without the vendor | Vendor contract owner (not provided) / Director of Claims. October 30, 2026. |
| S. Varga is both lead and alternate | No one is assigned if S. Varga is unavailable | Name and train a different alternate | Infrastructure Manager. October 16, 2026. |
| Plan and contact list are on the intranet | They may be unreachable in the outage they are meant for | Keep a protected copy that needs neither the intranet nor company sign-in | Infrastructure Manager. October 16, 2026. |
| Manual workaround and return to normal operation: not provided | It is unclear how claims are taken during an outage, or how service moves back | Document both, including how long the workaround can last | Director of Claims (workaround) and Infrastructure Manager (return). October 30, 2026. |

### Statement You Can Use Today

> "In May 2026 we restored the Claims Intake database in our second region in 3 hours 10 minutes, but we have not proven recovery of the full service, which has since moved to a new platform. Our review found that the current design does not meet the business's 1-hour data loss target or show that the 4-hour recovery target can be met, and that backups are not separated from the production account; corrective action has been recommended."

### Governance Note

October 6, 2026. Claims Intake (critical): DR plan v3.2 and the May 14, 2026 test were reviewed against the March 2026 BIA. Rating: Falls Short. Risk: High. Recommended decision: Reject. Worst-case data loss is 4 hours 40 minutes against a 1-hour RPO. The sign-in service's RTO is 6 hours against a service RTO of 4 hours. The test covered the database restore only and came before the container move (CHG-1184). Production and backups share one cloud account, which was raised as urgent. Missing: vendor recovery commitment, recovery order, data loss in the test, business approval of the targets, other technical dependencies, manual workaround, and return-to-normal steps. No target was changed in this review. Only the Director of Claims may relax one, based on the BIA.

### Recommended Next Action

The Infrastructure Manager should take a recovery redesign that meets the 1-hour RPO and 4-hour RTO to the Director of Claims by October 30, 2026 (recommended date). The separate backup copy starts now and does not wait for this.
