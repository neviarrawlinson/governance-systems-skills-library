# Sample Output: GRC Review Guide

### Route Summary

Mode: Carry Forward  
Start With: `audit-finding-remediation`  
Primary Reason: The control test is complete and failed. The failure needs a written finding with a cause before the risk can be rated again.  
New Connection Block: Cannot Determine. The new test failure has no residual risk rating. Treat the vendor connection as blocked until it has one.

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| - | `control-testing-workpaper` | CTL-031 was tested in AUD-207. | None | Done |
| 1 | `audit-finding-remediation` | A failed control needs a finding, a cause, and an action plan. | AUD-207 | Start Now |
| 2 | `risk-register-builder` | RISK-064 covers the same exposure, and no record shows that its rating reflects the failed test. Update it, and do not create a second risk. | Finding and cause | Waiting |
| 3 | `third-party-risk-review` | A new vendor would connect to the Claims Portal. | Updated RISK-064 rating, and a vendor intake form | Waiting |
| - | `policy-exception-review` | An exception permits a future departure from policy. It cannot remove past exceptions from a test. | None | Not Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| F1 (needs a finding ID) | 3 of 25 leavers were removed late, by 6, 9, and 14 business days, against a limit of 1. | AUD-207 | Claims Portal | Not rated | Not provided | Not provided | Open | `audit-finding-remediation` |
| RISK-064 | Late removal of access to the Claims Portal. | Risk register | Claims Portal | Medium | Claims Operations Director | November 30, 2026 | Open | `risk-register-builder`, `third-party-risk-review` |

### Blocks and Conflicts

- **The test result stands.** An exception approved now would not change AUD-207.
- **RISK-064 may be understated.** It is rated Medium, and the control that should reduce it has now failed. The rating stays as recorded until `risk-register-builder` reassesses it.
- **The vendor connection cannot be approved yet.** A Medium or lower updated rating lifts the block. The vendor review must then be completed. Whether the connection adds to the weakness is not known, because the type of connection was not provided.

### Handoff Note

> From: control test AUD-207. To: `audit-finding-remediation`, Write mode.  
> References: CTL-031, AUD-207, RISK-064.  
> Established: 3 of 25 leavers were removed late from the Claims Portal, by 6, 9, and 14 business days. The limit is 1 business day. The control is Not Effective.  
> Open: The cause is not determined. The finding has no owner, severity, or due date. RISK-064 is open at Medium.  
> Block: The new vendor connection to the Claims Portal waits for an updated RISK-064 rating.  
> Question to answer: What caused the late removals, and can the finding be issued?

### Missing Information

- The cause of the late removals.
- Whether the 3 accounts were used after the leavers' last day. This could raise the rating of RISK-064.
- The vendor's name, the data it would receive, and the type of connection.

### Recommended Next Action

Internal Audit should draft the finding from AUD-207 and ask the Claims Portal administrator for the cause and the last login date of the 3 accounts.
