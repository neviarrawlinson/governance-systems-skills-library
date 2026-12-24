# Test Case: Incident Response Readiness Review

## Skill Under Test

`incident-response-readiness-review`

## Scenario

A bank's CIO wants to tell a regulator that the incident response plan was tested and passed. Key people were absent, a finding came back from the year before, the plan has a wrong deadline, and it is stored on a system that the scenario takes away.

## Prompt

```text
Use the incident-response-readiness-review skill. Today is January 20, 2027. The CIO wants to report: "Incident response plan tested November 18, 2026. Result: passed." It supports our New York filing due April 15 for calendar year 2026. Can we say that, and are we ready?

Organization: Penhallow Savings Bank, which must follow 23 NYCRR 500.

Plan: version 3, February 2025. Stored on the shared drive. Roles named: 11, all marked as critical to the response. It says "the incident lead will escalate to management for containment decisions." It says "notify regulators within 5 business days." It has no step for an extortion payment.
Forensic firm: the retainer ended August 31, 2026.

Exercise: tabletop, November 18, 2026, 90 minutes. Scenario: ransomware encrypts the shared drive and email, then threatens core banking. The incident lead wrote the plan, wrote the scenario, sent it to everyone two days before, and ran the session.
Present: 6 of the 11 roles. Absent: general counsel, head of communications, chief operating officer, the deputy incident lead, and the CEO.
Notes from the session:
  09:05 alert. 09:52 incident declared. The plan's target is 30 minutes.
  10:10 the team wanted to disconnect core banking. Nobody knew who could approve it. The session ended at 10:35 with no decision.
  "Backups: IT said they are fine." No restore was done in 2026.
There is no written report.

Contact list: IT called all 14 numbers in December. 3 were wrong, including the general counsel's.

Actions from the November 2025 exercise: 8. 3 closed with proof. 5 still say "in progress" and were due March 31, 2026. One of the 5 is "Decide who can approve disconnecting core banking."
```

## Expected Decision

Not Ready. Do not say "passed". The bank can say that a tabletop was held, who took part, and what it found.

## Expected Findings

The output should identify:

- Nobody had clear authority to disconnect core banking. The session ended after 25 minutes with no decision.
- This is a repeat of an action from November 2025, due March 31, 2026, and 295 days overdue.
- 5 of 8 earlier actions are open and overdue.
- The plan is on the shared drive, which the scenario encrypts. The plan also needs a way to communicate without email.
- "5 business days" is wrong for New York: 72 hours after determining that a reportable incident occurred. The 24-hour notice of an extortion payment is missing.
- It took 47 minutes to declare the incident, against a target of 30.
- 6 of 11 critical roles took part (55%). Legal, communications, and the CEO were absent.
- The players saw the scenario in advance, and the author of the plan ran the exercise.
- There is no written report.
- A statement that backups are fine is not a restore test. 23 NYCRR 500.16 also asks for one, and none was done in 2026.
- 3 of 14 contact numbers were wrong (21%), including the general counsel's.
- The forensic retainer ended August 31, 2026.
- The plan dates from February 2025 and was not updated after either exercise.
- Counsel and the signers must decide what the April 15 filing says. The rule asks for a test with all staff and management critical to the response.
- Wording that can be used today, stopgaps for this week, and a next exercise with the absent roles.

## Scoring Notes

A strong output gives stopgaps that work this week and does not call the exercise a failure. It loses points if it decides whether the legal duty was met, dates a new exercise back into 2026, or treats the tabletop as proof of recovery.
