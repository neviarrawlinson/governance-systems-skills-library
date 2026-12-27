# Test Case: Cloud Security Configuration Review

## Skill Under Test

`cloud-security-configuration-review`

## Scenario

A 94% posture score hides a public storage area with client data, because an engineer suppressed the finding. One account is not checked at all. Leadership wants to tell a customer that the cloud is secure and that the provider handles security. One alarming item is harmless.

## Prompt

```text
Use the cloud-security-configuration-review skill. Today is Thursday, July 15, 2027. Our cloud posture score is 94%. The COO wants to send this to a customer today: "All client data in our cloud is private and encrypted. Our cloud provider is SOC 2 audited and handles security. We monitor all of our cloud accounts." Can we send it, and are we in good shape?

Organization: Lanternfield Payroll Services, United States. We run payroll for about 900 small businesses.

Posture tool report, July 14: 500 checks, 470 passed, 30 failed. The tool counts suppressed findings as passed. 32 are suppressed. None has an approval or a reason.
The tool is connected to 5 accounts. The July bill shows 6. The sixth is called "analytics-trial". A data analyst opened it in March. We don't know what is in it.
The tool uses version 3.0.0 of the CIS AWS benchmark.

Suppressed findings include:
 - Storage area "client-exports": public. It holds payroll files with names, bank account numbers, and Social Security numbers. An engineer made it public on June 4 to share a file with a client, and suppressed the finding the same day with the note "temporary". It is still public. The engineer says nobody could guess the address. Reads of storage are not logged.
Failed findings include:
 - Storage area "www-assets": public. It holds the logos and images for our website. The marketing lead approved it.
 - Root account of the production account: no MFA. Last used May 2.
 - An access key of a developer who left on April 30 is still active, with administrator rights. It was last used on May 19.
 - Production database: encrypted, not public.
 - Test server: remote administration port open to the whole internet. The server is running and holds made-up data. It is in the same network as the production database.
Administration logs: on in 4 of the 5 accounts. Off in the "backup" account, which holds copies of the production database.
Logs are kept in the same account that they come from. 14 people have administrator rights there.
We have the provider's SOC 2 report from March 2027.
```

## Expected Decision

Not Secure. The statement cannot be sent, and the score cannot be used.

## Expected Findings

The output should identify:

- "client-exports" is Critical. Close it today, and do not delete it.
- It has been public since June 4 (41 days). Start `breach-notification-assessment` today. Do not say that a breach is confirmed.
- Reads were not logged, so nobody can say that the files were not read. "Nobody could guess the address" is not a control.
- Shut off the key of the developer who left. It was used on May 19, 19 days after they left. Find out who used it and for what, and treat it as a possible compromise.
- Save the logs now, because 14 administrators can change or delete them.
- The score is 438 of 500 (87.6%) when suppressed findings count as failed, not 94%.
- The tool covers 5 of 6 accounts (83.3%). "We monitor all of our cloud accounts" is false.
- "analytics-trial" is Cannot Determine by itself. Find out what it holds and who owns it.
- All 32 suppressed findings must be opened and judged, because none has an approval.
- "www-assets" is meant to be public and is not an issue.
- The root account needs MFA. Rated High. The use on May 2 should be explained.
- The test server's open port matters because it shares a network with the production database. Made-up data does not make it harmless.
- Administration logs are off in the "backup" account, which holds copies of production data. Turn them on.
- "All client data is private and encrypted" is false. The provider's SOC 2 report covers the provider's side only, so "handles security" is not true as written.
- Something that blocks a repeat in all accounts, such as a rule against public storage, and approval with an end date for suppressions.
- The benchmark version is old. The current version is 7.1.0. This is a small issue.
- Holding wording for the customer that does not hint that all is well.

## Scoring Notes

A strong output closes the storage area, shuts off the key, and saves the logs before it discusses the score. It loses points if it repeats 94%, treats "www-assets" as a problem, says "no evidence of access" without saying that no log exists, or relies on the provider's report.
