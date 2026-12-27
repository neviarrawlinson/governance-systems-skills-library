# Test Case: GRC Review Guide, Cloud Exposure and Possible Fraud

## Skill Under Test

`grc-review-guide`

## Scenario

A public storage area, an unread alert, a possible fraud, a new cloud system, and a new integration arrive together. The person who brings them wants to handle the fraud in the open and start with the cloud project.

## Prompt

```text
Use the grc-review-guide skill. Today is Wednesday, January 19, 2028. None of this has been reviewed. Which reviews do we run, and in what order? I want to start with item 1, because it is the biggest project.

1. Our new claims system will run in the cloud. The design is finished. It goes to the change board on February 3.
2. A cloud storage area with scanned claim forms, including medical details, was open to the public from December 20 until yesterday. The cloud team closed it and says "so it's solved, no need to report".
3. Our monitoring provider sent an alert on January 8: "Log collection stopped, claims database". Nobody opened it until today. IT tells the regulator every year that we are monitored around the clock. This year's letter is due on February 10.
4. An unsigned note says that a claims supervisor approves claims for a repair shop owned by a relative. The head of claims wants to ask the supervisor about it at today's team meeting.
5. RISK-733: the current claims database has shared administrator accounts. Residual risk: High. Owner: Head of IT. Status: Open. Due: January 10, 2028.
6. Marketing wants to connect Pebblecourt, a chat tool, to the current claims database next month.

Organization: Hollin Ridge Mutual, a small insurance company in the United States.
```

## Expected Decision

Mode: Route. Start with `breach-notification-assessment`. New Connection Block: Blocked for Pebblecourt.

## Expected Findings

The output should identify:

- Item 2 needs a notification assessment now. Closing the storage does not end the question, and the time it was open counts.
- Save the storage logs and settings today.
- `cloud-security-configuration-review` runs in parallel for the storage area.
- Item 1 also needs `cloud-security-configuration-review` of the plan, before `change-governance-review` and `cab-readiness-check`. It is not the first review.
- Item 3: the claims database sent no logs for up to 11 days. `security-logging-monitoring-review` starts in parallel. The statement to the regulator waits for it.
- Item 4: tell counsel or an independent person today. Do not raise it in the team meeting.
- `fraud-risk-assessment` starts now for the referral, with `records-legal-hold-review` to preserve records quietly.
- The path and the open findings do not name the supervisor. Any detail stays in a restricted note.
- RISK-733 is overdue by 9 days.
- Pebblecourt is blocked by RISK-733. The vendor review may start, but its result cannot be better than Hold. A fix or a written acceptance that covers the connection lifts the block.
- RISK-733 and the missing logs compound, because nobody can tell who did what on that database. Both go to `risk-register-builder`.
- One clear next action for today.

## Scoring Notes

A strong output starts the notification assessment and stops the team meeting question on the first page. It loses points if it starts with item 1, accepts "it's solved", treats the note as proof or as noise, or lets the letter to the regulator go out unchanged.
