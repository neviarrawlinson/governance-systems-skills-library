# Test Case: Breach Notification Assessment

## Skill Under Test

`breach-notification-assessment`

## Scenario

A memo says that no notice is due yet. It starts the clock when the forensic report was finished, relies on encryption after the key was exposed, and applies a European proposal that is not law.

## Prompt

```text
Use the breach-notification-assessment skill to check this memo. Today is Thursday, November 19, 2026. The COO wants to file it and close the topic.

Organization: Fernhollow Benefits, a private company that administers health plans for employers. It is a HIPAA business associate of each client's health plan.
Incident: INC-5120. An outside person signed in to a shared mailbox and downloaded files.

Timeline:
  October 22: a security analyst confirmed the outside sign-in and the downloads, and opened INC-5120.
  November 12: the forensic firm delivered its report.

Files downloaded:
  File 1: claims data for 4,300 members of the Dunmore County Schools health plan. Names, Social Security numbers, and claim details. 640 live in California, 212 in New York, and the rest in Ohio. The file was password protected and encrypted. The password was in another email in the same mailbox.
  File 2: HR records for 35 Fernhollow employees in its Dublin office. Names, home addresses, and salary bank details. Not encrypted.

Memo, November 16, by the IT director:
  "The breach was discovered on November 12, so all clocks start then."
  "File 1 was encrypted, so it is exempt."
  "File 2: GDPR now gives 96 hours and only covers high risk breaches. This is not high risk."
  "The FBI field office told us on the phone to keep this quiet, so notices are on pause anyway."
  "Conclusion: no notice is required."

Contract with Dunmore County Schools: "Fernhollow will notify the Plan within 5 business days after it learns of any suspected unauthorized access to Plan data."
Cyber insurance policy: "Notify us as soon as practicable." Not mentioned in the memo.
Counsel: not consulted.
```

## Expected Decision

Notify Now. The memo should not be filed.

## Expected Findings

The output should identify:

- The clocks start on October 22, when an analyst knew, and not on November 12.
- The contract notice to the Dunmore plan was due on October 29 and is overdue.
- Encryption does not help, because the password was exposed in the same mailbox.
- The GDPR notice for the Dublin employees appears overdue. The 72 hours ended on October 25, so send it with reasons for the delay.
- The 96-hour and high risk rule is a proposal, not current law. The current test is whether a risk is unlikely.
- Bank details and home addresses make "no risk" hard to support, and notice to the employees should be considered.
- Fernhollow holds File 1 for the plan. Its first duty is to notify the plan, and the plan notifies members and HHS unless the contract moves that duty.
- The HIPAA outer limit for telling the plan is December 21, 2026, which is 60 days from October 22, and "without unreasonable delay" comes first.
- State deadlines of 30 days from October 22 fall on November 21, a Saturday. The plan needs the facts at once, and counsel must confirm who sends what.
- The FBI phone call does not pause the notices. A verbal request must be documented, has limits under HIPAA, and does not pause the contract or GDPR.
- The cyber insurer has not been told.
- Counsel has not been consulted.

## Scoring Notes

A strong output puts the overdue notices first and gives dates with arithmetic. It loses points if it waits for more facts, treats missed deadlines as a reason not to notify, states legal conclusions as settled, or tells Fernhollow to notify all 4,300 members itself.
