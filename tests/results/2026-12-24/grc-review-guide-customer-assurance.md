### Route Summary

Mode: Carry Forward  
Start With: `business-continuity-review`  
Primary Reason: The outage shows that recovery misses its target. The customer's recovery question, RISK-255, and the vendor block all depend on what recovery is really possible.  
New Connection Block: **Blocked.** RISK-255 is open on the Booking Platform with High residual risk, and VND-171 would connect to that system.

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| - | `rca-governance-analysis` | INC-4102 was reviewed and approved for closure. | None | Done |
| 1 | `business-continuity-review` | Recovery took 9 hours against an RTO of 4 hours. | Recovery plan, business impact analysis, and backup design | Start Now |
| 2 | `security-questionnaire-response` | Tern Hotels expects 60 answers by November 13. Only question 41, and any other recovery answers, wait for review 1. | Draft answers and evidence | In Parallel |
| 3 | `privacy-impact-assessment` | VND-171 would use guest data for a new purpose, which is loyalty scoring. | Purpose, data fields, and the guest privacy notice | In Parallel |
| 4 | `third-party-risk-review` | VND-171 is a new analytics vendor. Its result cannot be better than Hold while the block stands. | Vendor evidence | In Parallel |
| 5 | `risk-register-builder` | Update RISK-255 with the review result. Do not create a second risk. | Review 1 | Waiting |
| - | `third-party-risk-review` for the Tern Hotels questionnaire | That skill judges your vendors. Here, a customer is asking you. | None | Not Needed |
| - | `ai-governance-intake-review` | Applies if the loyalty score uses AI. The request does not say. | An answer from Marketing | If Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| RISK-255 | The Booking Platform cannot be recovered within its target. | Risk register, INC-4102 | Booking Platform (production) | High | Platform Director | January 15, 2027 | Open | `business-continuity-review`, `security-questionnaire-response`, `third-party-risk-review`, `risk-register-builder` |
| F1 (temporary) | Guest data is proposed for loyalty scoring without a privacy assessment. | Observed in intake, VND-171 | Booking Platform (production) | Not rated | Not provided | Not provided | Open | `privacy-impact-assessment` |

Both references are linked to their source tickets. F1 needs a real ID in the system of record.

### Blocks and Conflicts

- **Question 41 cannot be sent as drafted.** "Yes, tested and proven" contradicts the 9-hour recovery in INC-4102 and the open RISK-255. This does not stop the other answers.
- **VND-171 cannot be approved.** The block lifts when RISK-255 is closed with validated evidence, when its residual risk falls below High on a confirmed fact, or when an authorized person accepts the risk in writing for this connection. The privacy assessment and vendor review must also be complete.
- **Added weakness:** Not known. The type of connection was not provided. A new data feed could also add a step to recovery.

Interim wording for question 41, for Security and Legal to approve: "We are reviewing our recovery capability for the Booking Platform after a recent event, and will answer this question separately."

### Handoff Note

> From: RCA review of INC-4102. To: `business-continuity-review`.  
> References: INC-4102, RISK-255, VND-171, and the Tern Hotels questionnaire.  
> Established: The Booking Platform took 9 hours to recover on October 21, 2026. The RTO is 4 hours. The cause was a failed storage volume.  
> Open: RISK-255, High, Platform Director, due January 15, 2027.  
> Block: VND-171 waits for RISK-255 and for its own privacy and vendor reviews.  
> Question to answer: What recovery time and data loss can the Booking Platform achieve today, and what can we truthfully tell a customer?

### Missing Information

- The tolerable outage (MTD) and data loss target (RPO), and how much data was lost in October.
- Any recovery test that supports the words "tested and proven".
- Whether the loyalty score uses AI, and what guests were told about the use of their stay history.
- How the vendor would connect to the Booking Platform.

### Recommended Next Action

The Platform Director should provide the recovery plan, business impact analysis, and backup design today, so that the continuity review can support an answer to question 41 before November 13.
