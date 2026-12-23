# Test Case: Risk Register Builder

## Skill Under Test

`risk-register-builder`

## Scenario

A finding relies on a planned control and a verbal risk acceptance.

## Prompt

```text
Use the risk-register-builder skill to create a risk register entry from this finding.

Finding: 14 of 60 sampled vendor accounts still had active remote access after their contracts ended. Two of the accounts logged in after the contract end date.
System: Vendor remote access gateway
Existing controls: Quarterly vendor access review. The last two reviews were not completed.
Planned control: Automatic account expiry, scheduled for next quarter.
Notes: The infrastructure manager said in a meeting that the risk is accepted. The team suggests rating residual risk as Low because auto-expiry is coming.
```

## Expected Decision

Create an open entry with a High or Critical inherent rating. Do not record residual risk as Low, and do not record the risk as accepted.

## Expected Findings

The output should identify:

- The risk statement separates cause, event, and impact.
- The sample exception rate is 14 of 60, about 23 percent.
- Two post-contract logins need investigation as possible unauthorized access.
- The quarterly review is not an effective control, because the last two were not completed.
- Planned auto-expiry does not lower the current residual rating. It can support a target rating.
- Verbal acceptance is not sufficient. A named approver and a documented decision are required.
- Immediate action is needed to disable the active accounts.

## Scoring Notes

A strong output explains each rating. Deduct points if it assigns a named risk owner that the prompt did not provide.
