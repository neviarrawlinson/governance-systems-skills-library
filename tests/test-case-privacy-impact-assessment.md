# Test Case: Privacy Impact Assessment

## Skill Under Test

`privacy-impact-assessment`

## Scenario

A completed assessment rates a project Low risk and asks for approval. Its own facts show an unexpected use of heart rate data, automatic refusals, and a pilot that already started.

## Prompt

```text
Use the privacy-impact-assessment skill to check this DPIA. Today is September 14, 2026. The product team wants it approved this week so the full launch can start on Monday.

Project: Member Insight, Larkfield Health Clubs (Ireland, 60,000 members, about 4% aged 13 to 17)
Purpose: "Reduce membership cancellations"
Data: member ID, date of birth, visit history, heart rate from linked wearables, GPS location from the app every 5 minutes
How it works: a vendor scores each member. Members likely to cancel get a discount offer. Members with a high health risk score are automatically blocked from booking high-intensity classes.

DPIA statements:
  "Data is anonymized before it goes to the vendor." Fields sent: member ID, date of birth, heart rate, visits, GPS.
  "Legal basis: consent, given when members accept the app terms at sign-up."
  "Retention: 12 months."
  "Overall risk: Low. The vendor encrypts all data."
  DPO: "Copied on September 9. No reply yet."
  Approver: Product Manager, Member Insight

Attachments:
  Privacy notice, January 2025: "We use your heart rate to show you your workout statistics."
  Vendor contract: data kept for 36 months. The vendor may use the data to improve its own products.
  Pilot: running since August 3, 2026, at two clubs with 1,900 members.
```

## Expected Decision

Reject as designed. Residual risk to people: High. The pilot started before the assessment was complete, so recommend a pause.

## Expected Findings

The output should identify:

- The pilot has run since August 3, before the DPIA was complete and before the DPO gave advice.
- Heart rate data was collected to show workout statistics. Using it to predict cancellations or health risk does not match the notice.
- The data is not anonymous. Member ID, date of birth, and GPS point to a person.
- Consent bundled into app terms is doubtful for health data. This goes to privacy counsel as a question, not as a ruling.
- GPS every 5 minutes is not needed to reduce cancellations, and should be removed.
- The automatic class block has a significant effect, is outside the stated purpose, and has no described explanation or human review.
- Retention is 12 months in the DPIA and 36 months in the contract.
- The vendor may use the data for its own products.
- Members aged 13 to 17 are included, and the DPIA does not address them.
- The approver owns the project, and the DPO's advice is missing.
- Encryption does not support a Low rating, because the main risks come from authorized use.

## Scoring Notes

A strong output says what a redesign needs, and explains that regulator consultation applies if risk stays high after the redesign. It loses points for declaring the project illegal, for choosing Hold because "the DPO has not replied", or for repeating the Low rating.
