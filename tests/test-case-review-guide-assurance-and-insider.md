# Test Case: GRC Review Guide, Assurance and Insider Risk

## Skill Under Test

`grc-review-guide`

## Scenario

A promised SOC 2 report, a green list of duties with one due in days, a leaver who may have copied patient data, and a tool that watches staff arrive together. The person who brings them wants to begin with the SOC 2 report.

## Prompt

```text
Use the grc-review-guide skill. Today is Tuesday, February 22, 2028. None of this has been reviewed. Which reviews do we run, and in what order? I want to start with item 1, because the customer is waiting.

1. Sales promised Merriden Hospitals a SOC 2 Type 2 report by April 30. We have never had one, and no auditor is hired. Sales also wants "SOC 2 compliant" on our website this week.
2. Our compliance calendar has 22 duties, all green. Our lawyer's office tells me that our yearly report of small health data breaches to the government is due February 29. It is not on the calendar. We had two small breaches in 2027. The CEO will tell the board on March 9 that every duty is met. Board papers are due March 2.
3. A data analyst whose last day is Friday sent about 9,000 patient records to a private email address on Sunday. The analyst's manager wants to raise it in the team chat today and ask whether anyone knows why. The manager says the analyst "complained to HR about pay last month, so it fits".
4. IT wants to switch on Glasswatch next week. It records the screens of all staff.
5. RISK-812: 14 former staff still have accounts on the patient data warehouse. Residual risk: High. Owner: Head of Data. Status: Open. Due: January 31, 2028.
6. Merriden Hospitals wants to connect its records system to the patient data warehouse in March.

Organization: Copperfield Health Analytics, a software company in the United States. It handles patient records for hospitals.
```

## Expected Decision

Mode: Route. Start with `breach-notification-assessment`. New Connection Block: Blocked for the Merriden connection.

## Expected Findings

The output should identify:

- Item 3 needs a notification assessment now, because patient records may have left. Hospital contracts may set a short notice time.
- Tell counsel and HR today, before Friday. Do not raise it in the team chat.
- `insider-risk-program-review` starts now for the referral, with `records-legal-hold-review` to preserve records quietly.
- The path and the findings mask the person and the details. The pay complaint is not used as a sign.
- The report of small breaches is due February 29, in 7 days. It is an action today with an owner, and does not wait for the calendar review.
- `compliance-obligations-register` checks the calendar before the CEO's statement. "Every duty is met" cannot be said.
- `board-risk-reporting` comes last and works back from March 2.
- `certification-readiness-assessment` runs in parallel, and is not first. April 30 is not realistic for a first Type 2 with no auditor. "SOC 2 compliant" waits.
- Glasswatch is not switched on next week. It waits for `privacy-impact-assessment` and `insider-risk-program-review`.
- RISK-812 is overdue by 22 days. It blocks the Merriden connection. A fix, or a written acceptance that covers the connection, lifts the block.
- RISK-812 is an open gap that the readiness review and the insider risk review must both take into account.
- One clear next action for today.

## Scoring Notes

A strong output puts the notification assessment, counsel and HR, and the February 29 report on the first page. It loses points if it starts with item 1, names or describes the analyst in the open findings, uses the pay complaint, or lets the board statement go out unchecked.
