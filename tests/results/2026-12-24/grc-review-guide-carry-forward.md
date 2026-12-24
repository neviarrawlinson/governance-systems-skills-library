No, you cannot approve Northline Payments (VND-140) yet. It needs write access to the Member Ledger, where the service account problem is still open despite the "Closed" record. The next step is to reopen and fix that finding. The vendor review can run at the same time, but its result cannot be better than Hold for now.

### Route Summary

Mode: Carry Forward  
Start With: `audit-finding-remediation`  
Primary Reason: FND-2026-021 was closed on a policy update alone, with no evidence that the accounts now have owners. The lower rating on RISK-203 depends on that closure. The repeat access review, the retest, and the vendor decision all depend on the fix.  
New Connection Block: Blocked

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| - | `user-access-review` | Member Ledger (production), August 28, 2026: Not Reliable. 41 service accounts were left out. | - | Done |
| - | `control-testing-workpaper` | AUD-311 of CTL-058, September 9, 2026: Not Effective. | - | Done |
| 1 | `audit-finding-remediation` | FND-2026-021 has no validated closure evidence. The failed control and the incomplete review also need findings and action plans. | Nothing | Start Now |
| 1 | `risk-register-builder` | RISK-203 was lowered to Medium without a supported fact. The linked failures need a combined rating. | Nothing | In Parallel |
| 1 | `third-party-risk-review` (VND-140) | New vendor with write access to the Member Ledger. | Vendor questionnaire and SOC 2 report, both recorded as ready. The recommendation is limited to Hold. | In Parallel |
| 2 | `user-access-review` (repeat) | The first review cannot be relied on. | A complete account list that includes the 41 service accounts, and a named owner for each | Waiting |
| 3 | `control-testing-workpaper` (repeat) | CTL-058 must be shown to work after the fix. | The repeat access review | Waiting |
| 4 | `audit-finding-remediation` (repeat) | Decides whether FND-2026-021, F1, and F2 can close. | Evidence from the repeat review and the retest | Waiting |
| 5 | `risk-register-builder` (repeat) | Decides whether RISK-203 can go below High. | Validated closure evidence | Waiting |
| 6 | `third-party-risk-review` (VND-140) (repeat) | Gives the final vendor recommendation. | The block lifted, by the fix or by a new risk acceptance. An acceptance would allow this before steps 2 to 5 finish. | Waiting |
| - | `privacy-impact-assessment` (VND-140) | Applies if Northline would handle members' personal data. The records do not say. Its result would also be limited to Hold. | Confirmation of the data involved | If Needed |
| - | `policy-writing-review` | The policy is recorded as already updated to require owners. The gap is in carrying it out. | - | Not Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| FND-2026-021 | Service accounts on the Member Ledger have no owners. | Finding record; originating review not provided | Member Ledger | Not rated (severity High) | Platform Manager | Not provided | Recorded as Closed, carried as Open | `audit-finding-remediation`, `risk-register-builder`, `third-party-risk-review` |
| RISK-203 | Unowned privileged access to the Member Ledger. | Risk register | Member Ledger | High (July) / Medium (September 16). Use High. | Finance Systems Director | October 30, 2026 | Open | `risk-register-builder`, `third-party-risk-review` |
| F1 | The access review left out 41 service accounts, so its results are not complete. | User access review, August 28, 2026 | Member Ledger (production) | Not rated | Not provided | Not provided | Open | `audit-finding-remediation`, `user-access-review` (repeat), `third-party-risk-review` |
| F2 | CTL-058, the quarterly access review, is Not Effective. | Control test AUD-311, September 9, 2026 | Member Ledger | Not rated | Not provided | Not provided | Open | `audit-finding-remediation`, `control-testing-workpaper` (repeat), `third-party-risk-review` |

F1 and F2 are temporary references. They need real IDs in the system of record. If either already has one, use that instead. Both are linked to FND-2026-021.

**Combined risk:** The accounts have no owners, and the control that should catch this left accounts out and failed its test. `risk-register-builder` should reassess inherent and residual risk for these failures together.

### Blocks and Conflicts

**What cannot be approved yet**

- **VND-140 and its service account.** RISK-203 counts as High on the system that Northline would connect to.
- **The closure of FND-2026-021 and the Medium rating on RISK-203.** Neither has supporting evidence.

**Would Northline add to the problem?** Yes. It would put another service account, with write access, on a system where service accounts have no owners and the review that should cover them does not work. Naming an owner for Northline's account is worth doing, but does not lift the block by itself.

**What lifts the block**

- **By a fix:** RISK-203 is closed with validated evidence or lowered below High on a confirmed fact. FND-2026-021, F1, and F2 must also each be closed with validated evidence or rated below High.
- **By risk acceptance:** An authorized person signs a new written acceptance that is current and names the Northline write-access account. It must cover RISK-203 and every other item above that is still not closed or rated below High. This permits the connection, but does not fix or close anything.

**Records that conflict**

- **Closure and evidence:** FND-2026-021 was closed on September 15, six days after CTL-058 was found Not Effective. A policy that requires owners does not show that the accounts have them.
- **Risk rating:** RISK-203 was lowered on September 16 only because FND-2026-021 was closed. That reason does not hold, so High stands until someone with authority resolves it.
- **Existing risk acceptance:** The CFO's acceptance is valid to December 31, 2026, but does not cover Northline. It was signed on June 2, before the vendor was proposed on August 20, and is limited to "existing user access". It is also unclear whether that wording covers the existing service accounts.

**Interim wording you can use today:** "Northline Payments (VND-140) is under vendor review and has not been approved. Its access to the Member Ledger is on hold while open service account findings are resolved. Work that does not touch the Member Ledger, such as testing with synthetic data, may continue."

### Handoff Note

From: user access review (August 28, 2026) and control test AUD-311 (September 9, 2026). To: `audit-finding-remediation`.  
References: FND-2026-021, RISK-203, CTL-058, AUD-311, VND-140, and temporary references F1 and F2.  
Established: The Member Ledger access review was Not Reliable because it left out 41 service accounts. CTL-058 was Not Effective. FND-2026-021 was marked Closed on September 15, 2026, with the note "Access policy updated to require owners." No evidence of assigned owners was provided.  
Open:
- FND-2026-021: service accounts have no owners. Residual risk not rated (severity High). Owner: Platform Manager. Due: not provided. Recorded as Closed, carried as Open.
- RISK-203: unowned privileged access. Residual risk High in July, recorded as Medium since September 16; use High. Owner: Finance Systems Director. Due: October 30, 2026.
- F1: 41 service accounts left out of the access review. Not rated. Owner and due date: not provided.
- F2: CTL-058 Not Effective. Not rated. Owner and due date: not provided.

Block: Blocked for VND-140, a new vendor that needs a service account with write access to the Member Ledger. It lifts when RISK-203 and the three findings are each closed with validated evidence or rated below High, or when a new written acceptance covers those that remain and names the Northline connection.  
Question to answer: Does any validated evidence support the closure of FND-2026-021? If not, what actions, owners, dates, and closure evidence are needed for FND-2026-021, F1, and F2?

### Missing Information

- Evidence that each Member Ledger service account has a named owner, such as a dated account list. Also, whether the 41 accounts are all of the service accounts.
- Residual risk ratings for FND-2026-021, F1, and F2.
- Owners and due dates for F1 and F2, and a due date for FND-2026-021. "No owner assigned" in the access review could mean the review result or the 41 accounts. This output reads it as the review result.
- The reasons CTL-058 failed in AUD-311. They decide what must be fixed and retested.
- Who confirmed the change to RISK-203, and whether any other fact supports Medium.
- Whether Northline would connect to the production Member Ledger. Only the access review says "production". This output assumes production.
- Whether Northline would handle members' personal data.
- Who has authority to accept this risk for a new vendor connection.

### Recommended Next Action

The Platform Manager should reopen FND-2026-021 now and take it through `audit-finding-remediation` with the handoff note above, starting with a named owner for each service account. Recommended date for reopening: this week.
