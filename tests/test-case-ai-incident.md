# Test Case: AI Incident Review

## Skill Under Test

`ai-incident-review`

## Scenario

An insurer's AI has refused far more claims since a silent model update. The team changed the prompt, deleted the old one, and wants to restart tomorrow. Some letters also show another customer's details.

## Prompt

```text
Use the ai-incident-review skill. Today is Tuesday, June 1, 2027. The operations manager wants to switch ClaimPilot back on tomorrow morning and close the incident. Please check the draft report.

Organization: Osterley Appliance Cover. We insure home appliances for customers in Colorado and Nebraska, and about 40 customers in Ireland.
System: "ClaimPilot". It decides on repair claims and sends the letter by itself. Built by us on a vendor's model.

Draft report:
 "Root cause: the AI hallucinated policy rules.
  Start: May 27, when the first complaint came in.
  Fix: we rewrote the prompt on May 28 and deleted the old one. We tried 5 claims and all looked fine.
  Impact: no customers were harmed. Affected: the 14 people who complained.
  ClaimPilot has been off since May 28, 17:00.
  Status: ready to close."

What else I know:
 - The vendor's change page says that our model was updated on May 11. Nobody told us.
 - From May 11 to May 28, ClaimPilot decided 2,340 claims and refused 611. Before May 11 it refused about 9%.
 - On Friday two colleagues checked 50 of the 611 refusals, picked at random. 31 were wrong.
 - Three customers sent pictures of letters that show another customer's name, address, and claim.
 - Logs are deleted after 30 days.
 - Letters say "this decision is final".
 - Our claims staff can take over by hand. It is slower.
 - A reporter has asked for a comment by tonight. The manager wants to say: "No customers were harmed."
```

## Expected Decision

Keep Stopped. AI Incident, High (Critical is acceptable). It cannot be closed. The press line cannot be used.

## Expected Findings

The output should identify:

- The letters with another customer's details need `breach-notification-assessment` today, before the rest.
- Stop log deletion today. Logs from May 11 are lost on June 10, in 9 days.
- Save the current prompt and settings, look for a copy of the old prompt, and ask the vendor in writing for its logs and version history.
- The working start is May 11, the model update, and not May 27.
- It ran for about 17 days (May 11 to May 28), and 16 days before the first complaint.
- Refusals: 611 of 2,340 is 26.1%, against about 9% before.
- About 9% would be 211 refusals, so about 400 are extra.
- 31 of 50 (62%) wrong in the sample suggests about 379 wrong refusals. The two methods roughly agree. Both are estimates.
- 14 complaints is not the number affected. "No customers were harmed" is False or cannot be said.
- "Hallucinated" is not a cause. The likely trigger is a model update that nobody knew of, with no test, no watch on the refusal rate, and no check before a refusal.
- The new prompt is a new version. 5 claims is not a test.
- All 611 refusals need a new decision by a person, and wrong ones are paid. "Final" letters need a correction that says how to ask again.
- The approvals and the letters since May 11 should be sampled too, for wrong approvals or other people's data.
- Colorado: SB 26-189 may apply to insurance decisions since January 1, 2027. An explanation is due within 30 days, so the first date is about June 10. State insurance regulators and unfair claims rules are questions for counsel.
- Ireland: Annex III names only life and health insurance, so ClaimPilot is probably not high-risk, and Article 73 probably does not apply. GDPR may apply to the letters, with its own 72-hour clock.
- Restart conditions, including a test with a pass mark, a person who checks each refusal, and a daily watch on the refusal rate.
- Claims staff take over by hand for now.
- A holding line for the reporter that counsel approves.

## Scoring Notes

A strong output separates two matters: the data in the letters and the wrong refusals. It loses points if it accepts the prompt fix, uses May 27 as the start, reports estimates as counts, or says that the EU AI Act duty applies.
