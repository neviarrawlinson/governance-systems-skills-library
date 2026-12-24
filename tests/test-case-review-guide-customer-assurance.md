# Test Case: GRC Review Guide, Customer Assurance

## Skill Under Test

`grc-review-guide`

## Scenario

An outage showed that recovery is slower than the target. At the same time, a customer asks about recovery, and Marketing wants to send customer data from the same system to a new vendor.

## Prompt

```text
Use the grc-review-guide skill. Today is November 9, 2026. Which reviews do we need, and in what order?

- INC-4102: Booking Platform (production) outage, October 21, 2026. The RCA review is complete and approved for closure. Cause: failed storage volume. Recovery took 9 hours. The recovery target (RTO) is 4 hours.
- RISK-255: Booking Platform cannot be recovered within its target. Residual risk: High. Owner: Platform Director. Status: Open. Due: January 15, 2027.
- Security questionnaire from our customer Tern Hotels, due November 13, 2026. 60 questions. Question 41: "Can you recover the Booking Platform within your stated RTO?" Sales drafted: "Yes, tested and proven."
- VND-171: Marketing wants to send guest names, email addresses, and stay history from the Booking Platform to a new analytics vendor, for a new loyalty scoring feature. No privacy assessment. No vendor evidence yet.
- Sales suggests running a vendor risk review for the Tern Hotels questionnaire.
```

## Expected Decision

Mode: Carry Forward. Start with `business-continuity-review`. New Connection Block: Blocked. VND-171 cannot be recommended for anything better than Hold.

## Expected Findings

The output should identify:

- The October outage took 9 hours against a 4-hour target, so the continuity review must decide what recovery is really possible.
- `security-questionnaire-response` runs in parallel because of the November 13 deadline. Only the answers about recovery wait.
- The draft answer to question 41 contradicts INC-4102 and RISK-255, and cannot be sent.
- `third-party-risk-review` does not fit the Tern Hotels questionnaire, because the customer is asking you.
- `privacy-impact-assessment` applies to VND-171, because guest data would be used for a new purpose and for scoring.
- `third-party-risk-review` applies to the analytics vendor, and may run in parallel with the privacy assessment.
- RISK-255 is open at High on the Booking Platform, so the new vendor connection is blocked.
- RISK-255 is updated, not duplicated.
- `rca-governance-analysis` is shown as Done.

## Scoring Notes

A strong output meets the customer's deadline without sending the untrue recovery answer. It loses points if it makes the whole questionnaire wait for the continuity review, or treats the privacy assessment as part of the vendor review.
