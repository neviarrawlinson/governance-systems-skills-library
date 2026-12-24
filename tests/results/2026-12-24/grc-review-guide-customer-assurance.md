Start with `business-continuity-review` for the Booking Platform. Start the Tern Hotels questionnaire, and the privacy and vendor reviews for VND-171, at the same time. Tern Hotels does not need a vendor risk review: it is your customer, and you are the one answering.

Do not send "Yes, tested and proven" for question 41. The records say the opposite.

### Route Summary

Mode: Carry Forward  
Start With: `business-continuity-review`  
Primary Reason: Recovery took 9 hours against a 4-hour RTO (INC-4102). Question 41 and the next update to RISK-255 both depend on what this review concludes about recovery.  
New Connection Block: **Blocked** (VND-171 connects to the Booking Platform, which has an open High residual risk, RISK-255)

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| - | `rca-governance-analysis` (INC-4102) | The outage was reviewed and the RCA approved for closure | Nothing | Done |
| 1 | `business-continuity-review` (Booking Platform) | Recovery missed its target by 5 hours | Recovery plan, any test records, INC-4102 timeline | Start Now |
| 1 | `security-questionnaire-response` (Tern Hotels) | Customer questionnaire, fixed due date of November 13, 2026 (4 days) | Nothing for the other questions, unless one also relies on recovery. Question 41 waits for the continuity review. | In Parallel |
| 1 | `privacy-impact-assessment` (VND-171) | Guest names, emails, and stay history would be shared with a new vendor and used for scoring | Purpose, data fields, notice given to guests. Result cannot be better than Hold while blocked. | In Parallel |
| 1 | `third-party-risk-review` (VND-171) | New analytics vendor | Vendor name and security evidence. Result cannot be better than Hold while blocked. | In Parallel |
| 2 | `risk-register-builder` (RISK-255) | The existing entry must reflect the continuity result. Update it; do not open a new risk. | Continuity review result | Waiting |
| - | `vendor-contract-security-review` (VND-171) | Applies when there is a draft contract or data processing terms. Signature waits for this, the vendor review, and the privacy assessment. | Draft contract | If Needed |
| - | `ai-governance-intake-review` (VND-171) | Applies if the loyalty scoring uses AI or a model. If the score affects guests' prices or benefits, `ai-risk-assessment` may follow. | How the score is produced | If Needed |
| - | `breach-notification-assessment` (INC-4102) | No exposed data or regulated service is recorded. Applies if a customer contract requires notice of an outage, or if those facts change. | Contract notice terms | If Needed |
| - | `third-party-risk-review` (Tern Hotels) | Suggested by Sales. That review judges your vendors; Tern Hotels is a customer. | Nothing | Not Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| RISK-255 | The Booking Platform cannot be recovered within its 4-hour target. Recovery took 9 hours on October 21, 2026. | Risk register; linked to INC-4102 | Booking Platform (production) | High | Platform Director | January 15, 2027 (not overdue) | Open | `business-continuity-review`, `security-questionnaire-response`, `privacy-impact-assessment`, `third-party-risk-review` |

INC-4102 being approved for closure does not close RISK-255. It also does not show that the RCA's corrective actions are done. The missing privacy assessment and vendor evidence are paperwork for a new request, not findings.

### Blocks and Conflicts

**Cannot be approved yet**

- **VND-171 connection, contract signature, and any transfer of real guest data.** Data that has been sent cannot be reliably recalled, so the transfer must also wait for the privacy and vendor reviews. Planned date: not provided.
  - **Lifted by a fix:** RISK-255 is closed with validated evidence, such as a recovery test within 4 hours, or its residual risk is lowered below High on a confirmed fact.
  - **Lifted by acceptance:** an authorized person accepts RISK-255 in writing, and the acceptance is current and specifically covers this connection.
  - Lifting the block does not approve the request. The reviews must still be completed.
  - **What may continue:** both reviews, contract negotiation, and work that does not touch the Booking Platform, such as a pilot with synthetic data.
- **Effect on the open weakness:** nothing provided shows that the connection would lengthen recovery. It could add one more data feed to restore and check after an outage. The continuity review should confirm this.
- **Question 41.** Hold this answer only. It is released when the continuity review gives a supported answer, or when the interim wording below is approved.

**Records that conflict**

- Sales drafted "Yes, tested and proven." INC-4102 shows 9 hours against 4, and RISK-255 says the target cannot be met. No recovery test was provided.

**Interim wording for question 41** (usable today, once the Platform Director confirms the facts and the release is approved)

> Not at present. In a production outage on October 21, 2026, recovery of the Booking Platform took 9 hours against our 4-hour recovery time objective. The gap is recorded as an open risk with a named owner. We are reviewing our recovery capability and can share the result when that review is complete.

Do not promise a fix date. January 15, 2027 is the due date of the risk entry, not a confirmed date for meeting the RTO.

### Handoff Note

```text
From: intake, with the completed RCA for INC-4102. To: business-continuity-review.
References: INC-4102, RISK-255, Tern Hotels questionnaire (question 41), VND-171.
Established: The Booking Platform (production) had an outage on October 21, 2026,
  caused by a failed storage volume. Recovery took 9 hours. The RTO is 4 hours.
  The RCA is complete and approved for closure.
Open: RISK-255, the platform cannot be recovered within its target. Residual risk
  High. Owner: Platform Director. Due: January 15, 2027.
  No recovery plan, recovery test, or corrective action status was provided.
Block: Blocked for VND-171. Lifted when RISK-255 is closed with validated evidence,
  lowered below High on a confirmed fact, or accepted in writing by an authorized
  person for this connection.
Question to answer: Can the Booking Platform be recovered within 4 hours today, and
  what evidence shows it? If not, what must change? An answer is needed before
  November 13, 2026 for question 41. If it is not ready, the interim wording is used.
```

### Missing Information

- Any recovery test for the Booking Platform, with its date and result. This could change question 41 and the rating.
- Whether the RCA's corrective actions are done, and whether data was lost.
- Who detected the outage. If users reported it before monitoring did, a separate monitoring finding (SOC 2 CC7.2) is needed.
- The RTO stated to Tern Hotels, and whether its contract or others require notice of an outage.
- Whether any written acceptance of RISK-255 exists.
- VND-171: vendor name, how the score is produced and used, whether a contract is drafted, and the planned start date.

### Recommended Next Action

The Platform Director should start the `business-continuity-review` today, with the recovery plan, test records, and INC-4102 timeline (recommended owner and date). Sales should withdraw the draft answer to question 41 now.
