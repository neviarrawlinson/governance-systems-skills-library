**Northline Payments (VND-140) cannot be approved today.** It needs write access to the Member Ledger, and RISK-203 on that system must still be treated as High. The vendor review can continue, but it cannot recommend anything better than Hold.

### Route Summary

Mode: Carry Forward  
Start With: `audit-finding-remediation`  
Primary Reason: The control test failed, and FND-2026-021 was closed on a policy update with no evidence that the accounts now have owners. The risk rating and the vendor decision both depend on that finding.  
New Connection Block: Blocked

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| - | `user-access-review` | Member Ledger review, August 28, 2026: Not Reliable | - | Done |
| - | `control-testing-workpaper` | AUD-311 test of CTL-058, September 9, 2026: Not Effective | - | Done |
| 1 | `audit-finding-remediation` | FND-2026-021 has an unsupported closure. The two completed reviews produced failures that need finding records and action plans. | Nothing | Start Now |
| 2 | `third-party-risk-review` | VND-140 is a new vendor. Its documents can be reviewed now, with a recommendation no better than Hold. | Nothing to start. A better recommendation needs the block lifted. | In Parallel |
| 3 | `risk-register-builder` | RISK-203 was lowered because of the unsupported closure. The linked failures also need a combined reassessment of inherent and residual risk. | Corrected finding status and real IDs for F1 and F2 | Waiting |
| 4 | `user-access-review` (repeat) | The first review left out 41 service accounts | A complete account listing that includes them, and an owner for each service account | Waiting |
| 5 | `control-testing-workpaper` (repeat) | CTL-058 must be retested after the fix | A completed fix and the repeat access review | Waiting |
| 6 | `audit-finding-remediation` (repeat) | Findings can close only on validated evidence | A retest result that supports closure | Waiting |
| - | `change-governance-review` | Applies if the fix, or the Northline service account, requires a production change | A change request | If Needed |

After step 6, RISK-203 can be re-rated on the confirmed facts. The vendor recommendation can then be updated.

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| FND-2026-021 | Service accounts on the Member Ledger have no owners. | Finding record; original review not provided | Member Ledger | Not rated (severity: High) | Platform Manager | Not provided | Recorded as Closed, carried as Open | `audit-finding-remediation` |
| RISK-203 | Privileged access to the Member Ledger is unowned. Linked to FND-2026-021. | Risk register | Member Ledger | High (July) / Medium (September 16, 2026). **Use High.** | Finance Systems Director | October 30, 2026 (39 days left) | Open | `risk-register-builder` |
| F1 (temporary) | The access review left out 41 service accounts, so its result cannot be relied on. Linked to FND-2026-021. | User access review, August 28, 2026 | Member Ledger (production) | Not rated | Not provided ("No owner assigned") | Not provided | Open | `audit-finding-remediation` |
| F2 (temporary) | CTL-058, the quarterly access review, is not effective. Linked to F1. | AUD-311, September 9, 2026 | Member Ledger | Not rated | Not provided | Not provided | Open | `audit-finding-remediation` |

F1 and F2 need real IDs in the system of record. If AUD-311 already has an issued finding, use that ID for F2.

**Combined failure:** accounts have no owners, the access review missed 41 service accounts, and the control meant to catch such gaps failed. `risk-register-builder` should reassess these together. No new rating is assigned here.

### Blocks and Conflicts

**Cannot be approved yet:** VND-140, including its service account with write access to the Member Ledger.

- **Why:** RISK-203 is an unresolved risk on a production system, and its supported residual rating is High.
- **Effect of the connection:** It would add to the open weakness by putting another service account, with write access, on a system where service accounts have no owners.
- **Vendor documents:** The completed questionnaire and current SOC 2 report describe Northline. They do not fix the Member Ledger.

**What lifts the block (either route):**

1. **Fix.** RISK-203 is closed with validated evidence, or its residual risk is lowered below High on a confirmed fact. For example, the evidence could be a full service account listing with a confirmed owner for each account. FND-2026-021, F1, and F2 must also be closed with validated evidence or have a confirmed residual rating below High. An unrated finding still holds the connection.
2. **Risk acceptance.** A person with authority accepts these open risks in writing. The acceptance must be current and must specifically cover the Northline service account and its write access. This permits the connection but does not close any finding.

**What may continue:** the vendor document review, and any work that does not touch the Member Ledger, such as a pilot with synthetic data.

**Records that conflict:**

- **FND-2026-021 closure:** The note says "Access policy updated to require owners." A policy sets the rule. It does not show that any account now has an owner. The closure also came six days after CTL-058 tested Not Effective, and no retest is recorded.
- **RISK-203 rating:** It moved from High to Medium only because "FND-2026-021 closed." That closure is unsupported, so High applies until someone with authority resolves it.
- **CFO risk acceptance:** It is written and current to December 31, 2026, but it does not cover Northline. Its scope is "existing user access," and it was signed on June 2, before the vendor was proposed on August 20. The records also do not show that the CFO has authority to accept this risk.

**Interim wording that can be used today:**

> Interim, September 21, 2026: The Northline Payments (VND-140) vendor review is in progress. The questionnaire is complete and the SOC 2 report is current. Approval is on hold because Northline needs write access to the Member Ledger, where a High residual risk (RISK-203) on unowned privileged access remains open. The decision will be revisited when that risk is resolved, or when an authorized person accepts it in writing for this connection.

### Handoff Note

```text
From: user-access-review (August 28, 2026) and control-testing-workpaper
  (AUD-311, September 9, 2026).
To: audit-finding-remediation.

References: FND-2026-021, RISK-203, CTL-058, AUD-311, VND-140. F1 and F2 are
  temporary and need real IDs.

Established:
- The Member Ledger access review was Not Reliable. It left out 41 service accounts.
- CTL-058 (quarterly access review of the Member Ledger) tested Not Effective.
- FND-2026-021 was marked Closed on September 15, 2026. The only support recorded
  is "Access policy updated to require owners."
- RISK-203 was lowered from High to Medium on September 16, 2026 because of that closure.

Open:
- FND-2026-021: service accounts have no owners. Residual: Not rated (severity High).
  Owner: Platform Manager. Due: not provided. Recorded as Closed, carried as Open.
- RISK-203: unowned privileged access. Residual: High (July) / Medium (September 16);
  use High. Owner: Finance Systems Director. Due: October 30, 2026.
- F1: access review left out 41 service accounts. Residual: Not rated.
  Owner and due date: not provided.
- F2: CTL-058 not effective. Residual: Not rated. Owner and due date: not provided.

Block: VND-140 (Northline Payments, new vendor) is Blocked. It needs a service account
  with write access to the Member Ledger. The block lifts when RISK-203 and the linked
  findings are closed with validated evidence or confirmed below High, or when an
  authorized person accepts the risk in writing for this connection. The CFO acceptance
  of June 2, 2026 covers "existing user access" only.

Question to answer: Is there validated evidence that every Member Ledger service account
  has an owner? If not, reopen FND-2026-021. In either case, what action plan, owner, and
  due date apply to each of FND-2026-021, F1, and F2?
```

### Missing Information

- **Owner evidence:** any record showing that service accounts now have named owners.
- **The 41 accounts:** whether they are the same accounts as in FND-2026-021, and what access they hold.
- **AUD-311 detail:** why CTL-058 failed, and whether a finding was already issued.
- **F1 and F2:** residual ratings, owners, and due dates. Recommendation: the Finance Systems Director names the owners.
- **RISK-203:** who approved the change to Medium, and whether they had any other basis for it.
- **Acceptance authority:** who may accept a High risk on the Member Ledger.
- **System name:** whether "Member Ledger" and "Member Ledger (production)" are the same system. This output assumes they are.
- **Northline:** the date the connection is needed, any other systems it would touch, and who would own its service account.

### Recommended Next Action

The **Platform Manager** should take FND-2026-021 into `audit-finding-remediation` now, and either produce evidence that every Member Ledger service account has a named owner or reopen the finding.
