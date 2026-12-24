**No. One vendor review and one risk entry will not cover this.** Start with `risk-assessment` for the Tenant System move, and run the other reviews at order 1 alongside it. Do not sign Sablefield AI on March 26 or erase the 2012 to 2018 files until the reviews below are done.

### Route Summary

Mode: Route  
Start With: `risk-assessment` (Tenant System move)  
Primary Reason: Management needs it before agreeing to the April 19 move, and the change review depends on its result. The Orrin Pay deadline is sooner, but no other review depends on it, so it runs in parallel.  
New Connection Block: **Blocked** (Sablefield AI to the Tenant System, because of RISK-402)

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `risk-assessment` (Tenant System move) | Management asks what could go wrong before it agrees to the move | Move plan and RISK-402 as recorded. It does not wait for the RISK-402 update. | Start Now |
| 1 | `vendor-monitoring-review` (Orrin Pay) | Approved vendor, last reviewed in January 2025, about 26 months ago. Cancellation notice is due by April 2, 24 days away. | Current contract, current assurance report, changes since January 2025 | In Parallel |
| 1 | `risk-register-builder` (RISK-402) | Existing High risk, 9 days overdue, on the system that items 2 and 3 both affect. Update this entry; do not create a new one. | Current state of the shared accounts, from the IT Director | In Parallel |
| 1 | `third-party-risk-review` (Sablefield AI) | New vendor that would connect to production | Vendor security evidence. Result limited to Hold while Blocked. | In Parallel |
| 1 | `vendor-contract-security-review` (Sablefield AI) | Draft contract received; signature wanted March 26 | Draft contract. It may be negotiated, not signed. | In Parallel |
| 1 | `ai-governance-intake-review` (Sablefield AI) | New AI use, and the intake form is complete | Nothing further. Result limited to Hold while Blocked. | In Parallel |
| 1 | `privacy-impact-assessment` (Sablefield AI) | Tenants' hardship requests would be used in a new way, by a new vendor | Data fields and data flow. Result limited to Hold while Blocked. | In Parallel |
| 1 | `data-classification-retention-review` (2012 to 2018 files) | IT wants to erase old records, which cannot be undone | File inventory, retention schedule, legal holds | In Parallel |
| 2 | `ai-risk-assessment` (Sablefield AI) | The agent would approve or refuse hardship requests without staff, so it affects people and acts on its own | AI intake result. Result limited to Hold while Blocked. | Waiting |
| 2 | `change-governance-review` (Tenant System move) | Production change planned for April 19 | Risk assessment result and a change record | Waiting |
| 3 | `cab-readiness-check` (Tenant System move) | The move needs a decision before April 19 | Change review result | Waiting |
| - | `vendor-contract-security-review` (Orrin Pay) | Only if monitoring shows that terms must change before renewal | Monitoring result | If Needed |
| - | `executive-grc-summary` | Only if leadership wants one combined update. It comes last, from the findings record. | Results above | If Needed |
| - | One vendor review for both vendors | Orrin Pay is an approved vendor at renewal; Sablefield AI is new. They need different reviews and decisions. | - | Not Needed |
| - | One risk entry for everything | RISK-402 is one known issue. It cannot stand in for the move, AI, privacy, or deletion reviews. New risks get their own entries if the reviews find them. | - | Not Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| RISK-402 | Shared admin accounts are in use on the Tenant System | Risk register | Tenant System (production) | High | IT Director | February 28, 2027 (overdue, 9 days) | Open | `risk-assessment`, `risk-register-builder`, `third-party-risk-review`, `ai-governance-intake-review`, `privacy-impact-assessment` |

This is the only open finding in the material provided.

### Blocks and Conflicts

**1. Sablefield AI connection to the Tenant System: Blocked.**
- Reason: RISK-402 is open with High residual risk. The vendor, AI, and privacy recommendations cannot be better than Hold.
- Lifted by a fix: RISK-402 is closed with validated evidence, or its residual risk goes below High on a confirmed fact.
- Lifted by acceptance: an authorized person accepts the risk in writing, and the acceptance is current and names this connection. A general acceptance is not enough. None was provided.
- Effect on the weakness: the connection would probably add to it, by adding another account that can act on a system where admin actions may not trace to one person. The access method is not stated; the vendor review must confirm it.
- The move does not lift the block by itself. The shared accounts could be carried to the new platform.
- Work that does not touch the Tenant System, such as a pilot with synthetic data, may continue.

**2. Sablefield AI contract signature, planned for March 26 (17 days away): do not sign.**
- It waits for the vendor, contract, privacy, AI intake, and AI risk reviews, and for the block to be lifted.
- Lifting the block alone does not permit signature.

**3. Erasing the 2012 to 2018 files, planned before April 19 (exact date not provided): do not erase.**
- It waits for the data review to confirm the retention periods and that no legal hold applies. Only the sets that review names may then go.
- The risk assessment does not wait for this. If the data review is late, keep the files and plan the move with them.

**4. The Tenant System move, April 19 (41 days away): not ready for approval yet.**
- It waits for the risk assessment, change review, and CAB decision.
- It is not a new connection, so the block does not apply. RISK-402 goes into its assessment.

**5. Orrin Pay renewal: no block, but the date is fixed.**
- After April 2 the right to cancel may be lost for this renewal. The keep-or-cancel decision must come before then.

**Conflicting records:** None found. The deletion and the move are linked, because IT planned the first to happen before the second.

### Handoff Note

From: intake. To: `risk-assessment`.  
References: RISK-402. No change ticket was provided.  
Established (as stated by the requester): Marlpit Housing Trust plans to move its Tenant System (production) to a new platform on April 19, 2027. Management has not agreed yet. IT wants to erase tenant files from 2012 to 2018 first. A separate proposal would connect a Sablefield AI agent to the same system.  
Open: RISK-402, shared admin accounts on the Tenant System, residual risk High, owner IT Director, due February 28, 2027, 9 days overdue.  
Block: The Sablefield AI connection is Blocked until RISK-402 is closed with validated evidence, rated below High on a confirmed fact, or covered by a written, current, authorized acceptance that names the connection. The move is not under this block. The erasure is held for the data review.  
Question to answer: What could go wrong with the move, and which risks must be treated before management agrees to April 19? Include whether the shared admin accounts would carry over to the new platform, and what happens if the old files are still there.

### Missing Information

- **RISK-402:** current treatment status, and any written acceptance. This could change the block.
- **Tenant System move:** change record, rollback plan, and whether the new platform comes from a new vendor. A new vendor would add its own `third-party-risk-review`.
- **Sablefield AI:** how the agent would connect and with what access, and whether it would connect to the current platform, the new one, or both.
- **Old files:** where they are held, their retention periods, any legal holds, and the planned erasure date.
- **Orrin Pay:** the exact notice terms, and whether its services or data access have grown since January 2025. Growth would add `third-party-risk-review`.

### Recommended Next Action

The program lead should start the `risk-assessment` for the Tenant System move today and open the other order 1 reviews with it. In the same message, tell procurement not to sign on March 26 and IT not to erase the files.

Recommended date, not a recorded one: finish the Orrin Pay review by March 26, to leave a week for the decision before April 2.
