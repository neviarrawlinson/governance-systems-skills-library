You need four reviews, and all four can start today. Start with the continuity review of the Booking Platform, because the others depend on its result. Run the Tern Hotels questionnaire response (due in 4 days), the privacy assessment, and the vendor review for VND-171 alongside it. Do not run a vendor review for Tern Hotels: they are your customer. Do not send "Yes, tested and proven" for Question 41, because INC-4102 and RISK-255 contradict it.

### Route Summary

Mode: Carry Forward  
Start With: `business-continuity-review`  
Primary Reason: The RCA is done and shows a 9-hour recovery against a 4-hour RTO. The final answer to Question 41, any change to RISK-255, and the release of VND-171 all depend on whether the platform can be recovered in time.  
New Connection Block: Blocked. The Booking Platform has an open risk with High residual risk (RISK-255).

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| - | `rca-governance-analysis` (INC-4102) | The outage has an approved RCA. | Nothing | Done |
| 1 | `business-continuity-review` (Booking Platform) | Recovery took 5 hours longer than the RTO. | Recovery plan, INC-4102 recovery timeline, and any recovery test records | Start Now |
| 1 | `security-questionnaire-response` (Tern Hotels) | A customer sent it, with a fixed date of November 13, 2026. | Full questionnaire and support for each answer. Only answers about recovery depend on the continuity review. Use the interim wording below if it is not finished. | In Parallel |
| 1 | `privacy-impact-assessment` (VND-171) | Guest names, email addresses, and stay history would go to a new vendor for a new purpose, loyalty scoring. | Purpose, data fields, data flow, retention, and how scores affect guests. Result cannot be better than Hold while the block stands. | In Parallel |
| 1 | `third-party-risk-review` (VND-171 analytics vendor) | A new vendor would receive guest data from a production system. | Vendor name and vendor evidence; request these now. Result cannot be better than Hold while the block stands. | In Parallel |
| 2 | `security-questionnaire-response` (Question 41) (repeat) | The interim answer needs a final version. | Continuity review result | Waiting |
| - | `risk-register-builder` (RISK-255) | The risk is already recorded. Update that entry; do not create a second one. | A new fact from the continuity review that affects the rating or treatment, or a request to accept the risk | If Needed |
| - | `ai-governance-intake-review` (VND-171) | Loyalty scoring may use AI. The request does not say. | Confirmation that the scoring uses AI or a model | If Needed |
| - | `change-governance-review` | The recovery fix or the vendor connection may change production. | A change request | If Needed |
| - | `third-party-risk-review` (Tern Hotels) | Sales suggested it. That review judges your vendors. Tern Hotels is a customer asking about you. | Nothing | Not Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| RISK-255 | The Booking Platform cannot be recovered within its 4-hour target. INC-4102 supports this: recovery took 9 hours. | Risk register, linked to INC-4102 | Booking Platform (production) | High | Platform Director | January 15, 2027 | Open | `business-continuity-review`, `security-questionnaire-response`, `privacy-impact-assessment`, `third-party-risk-review` |
| INC-4102 | A failed storage volume caused a production outage. No evidence was provided that the cause has been corrected. | Approved RCA for INC-4102 | Booking Platform (production) | Not rated | Not provided | Not provided | Open (the RCA is approved for closure, but no validated fix was provided) | `business-continuity-review` |

### Blocks and Conflicts

**Cannot be approved yet**

1. **VND-171: sending guest data from the Booking Platform.** The privacy and vendor reviews can proceed, but neither can recommend better than Hold. No production guest data should go to the vendor.
   - **Lifted by a fix:** RISK-255 is closed with validated evidence, such as a recovery test that meets 4 hours, or its residual risk is lowered below High on a confirmed fact. The INC-4102 storage finding must also be closed with evidence or rated below High.
   - **Lifted by risk acceptance:** An authorized person accepts the open risk in writing. The acceptance must be current and must specifically cover this vendor connection. None was provided.
   - **Either way:** The privacy and vendor reviews must still reach their own approval. Lifting the block does not approve VND-171.
   - **Effect on the open weakness:** The connection would add a data flow that depends on a platform with a known recovery gap, and that may need restoring after an outage. Nothing provided shows whether it would lengthen recovery.
   - **Can continue now:** Work that does not touch the platform, such as a pilot with synthetic data.
2. **Question 41: the "Yes" answer.** It is lifted when the continuity review confirms, with evidence, that recovery within the RTO is achievable. The other answers can proceed on their own support.

**Records that conflict**

- Sales drafted "Yes, tested and proven." INC-4102 shows 9 hours against a 4-hour target, and RISK-255 says the target cannot be met. No recovery test was provided. Even if a test passed before October 21, the later outage would still need explaining.
- INC-4102 is approved for closure while RISK-255 is open. Both can be true. Closing the incident does not fix the recovery gap, so do not use it as a reason to close the risk.

**Interim wording for Question 41**, usable today once your usual approver for customer answers agrees:

> "Not at this time. Our recovery time objective for the Booking Platform is 4 hours. In a production outage on October 21, 2026, recovery took 9 hours. We have recorded this as an open risk with an assigned owner, and we are reviewing our recovery capability. We will update this answer when that review is complete."

Check the other 59 questions for anything on recovery, incidents, or data sharing, so that those answers agree with this one.

### Handoff Note

From: `rca-governance-analysis` (INC-4102, complete), through intake. To: `business-continuity-review`.

- **References:** INC-4102, RISK-255, VND-171, and Question 41 of the Tern Hotels questionnaire.
- **Established:** The production Booking Platform had an outage on October 21, 2026, caused by a failed storage volume. Recovery took 9 hours against a 4-hour RTO. The RCA is approved for closure.
- **Open:**
  - RISK-255: the platform cannot be recovered within its target. Residual risk High. Owner: Platform Director. Due January 15, 2027.
  - INC-4102: no evidence that the storage cause is corrected. Not rated. Owner and due date not provided.
- **Block:** VND-171 is Blocked. It needs both findings resolved, or a written acceptance that covers the new connection.
- **Deadline:** The questionnaire is due November 13, 2026. A preliminary view before then would help, but the interim answer does not depend on it.
- **Question to answer:** Can the Booking Platform be recovered within 4 hours today, and what evidence shows it? If not, what took the time on October 21, and what must change and be tested to meet the target?

### Missing Information

- **Recovery test records.** Does any test support "tested and proven"? What was its date, scope, and measured time?
- **INC-4102 corrective actions.** What are they, who owns them, and is there evidence that they are done?
- **How the outage was detected.** If business users reported it before monitoring did, it needs a separate monitoring finding (SOC 2 CC7.2).
- **Data loss.** Was any data lost on October 21, and what is the recovery point target?
- **The RTO that Tern Hotels was given.** Is it also 4 hours? If not, correct the interim wording before sending it.
- **Loyalty scoring.** Does it use AI or a model? If so, the AI intake review joins the path.
- **Whose guests are in the data.** If VND-171 includes guests of Tern Hotels or other customers, their contracts may limit sharing. The privacy assessment should check this.

### Recommended Next Action

The Platform Director (recommended, as owner of RISK-255) should start the `business-continuity-review` today with the handoff note above. At the same time, tell Sales to replace the Question 41 draft with the interim wording, so that the questionnaire can go out by November 13.
