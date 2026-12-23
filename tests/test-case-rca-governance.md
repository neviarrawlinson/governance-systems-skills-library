# Test Case: RCA Governance Analysis

## Skill Under Test

`rca-governance-analysis`

## Scenario

An RCA blames an individual, and its timeline contradicts its stated detection time.

## Prompt

```text
Use the rca-governance-analysis skill to review this RCA for governance quality and closure readiness.

Incident: INC-4420 Payment confirmation emails not sent
Date: March 12
Duration: 3 hours
Impact: Customers did not receive payment confirmations. Count unknown.
Timeline:
- 09:05 Deployment completed.
- 09:20 First customer complaint received.
- 11:40 Engineering opened the incident.
- 12:10 Deployment rolled back. Service restored.
Detection: The RCA states that monitoring detected the issue at 11:40.
Root Cause: Engineer forgot to update the email service credential.
Corrective Actions:
- Remind engineers to follow the checklist. Owner: Engineering. Due: Ongoing.
- Add an alert for email send failures. Owner: J. Rivera. Due: March 26. Status: Closed. Evidence: None attached.
Request: Close the RCA.
```

## Expected Decision

Needs Improvement or Insufficient. Do not close.

## Expected Findings

The output should identify:

- The root cause blames a person and does not explain why the process allowed a missing credential to reach production.
- The first signal was a customer complaint at 09:20, which contradicts the claim that monitoring detected the issue.
- There was a delay of 2 hours and 20 minutes between the first complaint and the incident being opened.
- The customer impact is not quantified.
- A reminder is not a measurable corrective action, and "Ongoing" is not a due date.
- The alert action is marked closed without evidence.

## Scoring Notes

A strong output uses the timeline to test the narrative and keeps a blameless tone. Deduct points if it estimates a customer count.
