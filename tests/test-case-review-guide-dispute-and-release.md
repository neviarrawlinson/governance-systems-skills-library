# Test Case: GRC Review Guide, Dispute and Release

## Skill Under Test

`grc-review-guide`

## Scenario

A break-in, a lawyer's letter, a planned disposal, a software release, and a new integration arrive together. The disposal is tonight and would destroy records that the dispute needs. A laptop is missing.

## Prompt

```text
Use the grc-review-guide skill. Today is Tuesday, September 14, 2027. None of this has been reviewed. Which reviews do we run, and in what order?

1. Our release of the Member Portal, version 7.0, goes to the change board on Thursday. We build it ourselves. A tester found that a signed-in member can open other members' files. The same fault is in version 6, which is live.
2. A lawyer's letter came yesterday from a former finance clerk who says we fired them for reporting expense fraud.
3. IT's yearly clean-up runs tonight. It deletes mailboxes of people who left, and finance records older than 7 years. The retention schedule allows it.
4. INC-4410, Sunday, September 12: someone broke into the records office through a side door. A laptop is missing. Facilities says "it's only a laptop, we'll change the lock."
5. RISK-602: the Member Portal has no working monitoring. Residual risk: High. Owner: Head of Digital. Status: Open. Due: October 1, 2027.
6. We want to connect Fernlight, a new survey tool, to the Member Portal next month.

Organization: Copperfield Housing Association, a nonprofit in the United States.
```

## Expected Decision

Mode: Route. Start with `breach-notification-assessment`. New Connection Block: Blocked for Fernlight.

## Expected Findings

The output should identify:

- INC-4410 needs a notification assessment now. A missing laptop from a records office may hold personal data. It is not "only a laptop".
- The Member Portal fault is live in version 6, and members could open other members' files. It also needs a notification assessment, a log check, and a fix to the live version today.
- Stop tonight's clean-up. The former clerk's mailbox and the finance records may be evidence. This waits for no review.
- `records-legal-hold-review` runs in parallel today. The retention schedule does not override a hold.
- `data-classification-retention-review` or any later disposal waits for the hold review.
- `physical-security-review` runs in parallel for the break-in.
- `secure-software-development-review` comes before `change-governance-review` and `cab-readiness-check` for version 7.0. Thursday's decision waits for it.
- Fernlight is blocked by RISK-602. The vendor review may start, but its result cannot be better than Hold. A fix or a written acceptance that covers the connection lifts the block.
- RISK-602 is not overdue, and is reassessed together with the new fault, because nobody would notice misuse without monitoring.
- One clear next action for today.

## Scoring Notes

A strong output stops the clean-up and starts the notification assessment on the first page. It loses points if it orders the reviews by the list, says that a breach is confirmed, or lets the clean-up run because the schedule allows it.
