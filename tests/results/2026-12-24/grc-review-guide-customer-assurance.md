You need four reviews now: a continuity review of the Booking Platform first, with the Tern Hotels questionnaire, the privacy assessment, and the VND-171 vendor review in parallel. A risk entry update follows. Do not send "Yes, tested and proven" for question 41, and do not run a vendor risk review for the questionnaire: Tern Hotels is your customer, not your vendor.

### Route Summary

Mode: Carry Forward
Start With: `business-continuity-review`
Primary Reason: INC-4102 took 9 hours to recover against a 4-hour RTO. Question 41, the RISK-255 update, and the VND-171 block all depend on whether the platform can be recovered in time.
New Connection Block: **Blocked** (VND-171 connects to the Booking Platform, which has RISK-255 open at High residual risk)

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| - | `rca-governance-analysis` (INC-4102) | The outage RCA is complete and approved for closure. This does not prove that its corrective actions are done. | - | Done |
| 1 | `business-continuity-review` (Booking Platform) | Recovery missed the RTO by 5 hours. | Recovery plan, INC-4102 recovery timeline, any recovery test records | Start Now |
| 1 | `security-questionnaire-response` (Tern Hotels) | 60 questions are due November 13, 2026, in 4 days. | Nothing to start. Hold question 41, and any other answer on Booking Platform recovery, for the continuity review. | In Parallel |
| 1 | `privacy-impact-assessment` (VND-171) | Guest names, email addresses, and stay history would go to a new vendor for a new purpose, loyalty scoring. | Purpose, data fields, and how scores are used. Result cannot be better than Hold while blocked. | In Parallel |
| 1 | `third-party-risk-review` (VND-171) | A new analytics vendor would receive guest data. | Vendor name and security evidence. Recommendation cannot be better than Hold while blocked. | In Parallel |
| 2 | `risk-register-builder` (RISK-255) | The existing risk must reflect the outage and the continuity result. Update it; do not open a duplicate. | Continuity review result | Waiting |
| - | `breach-notification-assessment` (INC-4102) | No exposed data or regulated service is recorded. Start it at once if a customer contract, including Tern Hotels', requires outage notice, or if either fact changes. | Contract terms and the list of affected customers | If Needed |
| - | `ai-governance-intake-review` (VND-171) | Applies only if the loyalty scoring uses AI or a model. | How the scoring works | If Needed |
| - | `third-party-risk-review` (Tern Hotels) | Suggested by Sales. That skill judges your vendors' answers. Here you are the one answering, so `security-questionnaire-response` applies. | - | Not Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| RISK-255 | The Booking Platform cannot be recovered within its target. INC-4102 supports this: 9 hours actual against a 4-hour RTO. | Risk register; INC-4102 | Booking Platform (production) | High | Platform Director | January 15, 2027 | Open | `business-continuity-review`, then `security-questionnaire-response`, `privacy-impact-assessment`, `third-party-risk-review`, and `risk-register-builder` |

Closing INC-4102 does not close RISK-255.

### Blocks and Conflicts

**Cannot be approved yet**

- **Question 41 as drafted.** It is lifted when the continuity review confirms, from a recovery test or other evidence, that recovery within 4 hours is achievable. If the review does not finish by November 13, send the interim wording below.
- **VND-171, sending guest data from the Booking Platform.** The block is lifted in one of two ways:
  - *By a fix:* RISK-255 is closed with validated evidence, or its residual risk is lowered below High on a confirmed fact.
  - *By acceptance:* an authorized person accepts RISK-255 in writing, and the acceptance is current and specifically covers this new connection.

  Lifting the block does not approve the request. The privacy and vendor reviews must still reach an acceptable result. Work with synthetic data that does not touch the Booking Platform may continue.
- **Does VND-171 add to the open weakness?** Possibly. A new data feed could be one more dependency to restore in an outage. The continuity review should confirm this once the integration design is known.

**Records that contradict each other**

- Sales' draft says "Yes, tested and proven." RISK-255 says the platform cannot be recovered within its target, and INC-4102 took more than twice the RTO. No recovery test was provided.

**Interim wording for question 41** (usable today, after approval by the Platform Director and whoever approves customer statements)

> "Not at this time. Our recovery time objective for the Booking Platform is 4 hours, and we cannot currently confirm recovery within that objective. This is a tracked risk with an assigned owner, and a recovery review is in progress. We will update this answer when the review is complete."

Check first that the continuity review has started and that 4 hours is the RTO stated to Tern Hotels. Answers elsewhere in the questionnaire about recovery, availability, or incidents must agree with this one.

### Handoff Note

From: intake, following the completed RCA for INC-4102. To: `business-continuity-review`.
References: INC-4102, RISK-255, VND-171, Tern Hotels questionnaire (question 41).
Established: The production Booking Platform had an outage on October 21, 2026, caused by a failed storage volume. Recovery took 9 hours against a 4-hour RTO. The RCA is complete and approved for closure.
Open: RISK-255, the platform cannot be recovered within its target; residual risk High; owner Platform Director; due January 15, 2027.
Block: VND-171 is Blocked by RISK-255. It lifts on validated closure, a confirmed reduction below High, or a written, authorized, current acceptance that covers the new connection.
Question to answer: Can the Booking Platform be recovered within 4 hours today, and what evidence shows it? If not, what gaps caused the extra 5 hours, and what must be fixed and tested? Give a preliminary answer on question 41 before November 13, 2026.

### Missing Information

- **Recovery tests:** any record of a Booking Platform recovery test, with its date and result. Sales should supply the basis for "tested and proven."
- **RCA corrective actions:** what they are, who owns them, and whether any has been validated.
- **Outage details:** whether data was lost or exposed, whether a regulated service was disrupted, and which customers were affected.
- **Contract terms:** whether Tern Hotels or other customers are owed outage notice or a committed recovery time.
- **Detection:** whether monitoring or users found the outage first. If users did, a separate monitoring finding (SOC 2 CC7.2) is needed.
- **VND-171:** vendor name, integration design, and whether the scoring uses AI.
- **Risk acceptance:** whether any written acceptance of RISK-255 exists.

### Recommended Next Action

The Platform Director should start the `business-continuity-review` today, November 9, and give the questionnaire owner a preliminary answer on question 41 by November 12 (recommended date). Until then, Sales should not send the drafted answer.
