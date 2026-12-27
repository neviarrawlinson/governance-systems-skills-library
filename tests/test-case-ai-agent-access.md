# Test Case: AI Agent Access Review

## Skill Under Test

`ai-agent-access-review`

## Scenario

A finance agent works with the access of the finance director's assistant, reads supplier emails, and can pay and change bank details. It changed one supplier's bank details after an email, and nobody checked. A second agent still runs on the key of someone who left.

## Prompt

```text
Use the ai-agent-access-review skill. Today is Thursday, March 11, 2027. An auditor asked how we control our AI agents. My draft answer: "Our agents only do what we tell them to, and a human approves every payment." Is that right?

Organization: Tamsin Creek Foods, 210 staff.

Agent 1, "Ledger Helper". Handles supplier invoices. Built by our finance team in November.
 - It signs in with the account of Morgan, assistant to the finance director. That account can read the whole company drive and the director's mailbox, send mail, create payments, and change supplier bank details.
 - It reads the invoices inbox. Anyone can write to it.
 - Its instructions say: "Never pay more than $5,000 without asking."
 - Payments wait for a click by Morgan. Last week: 214 approvals in 9 minutes. None refused. The bank has no limit for this account.
 - It has 23 tools. In the last 60 days it used 6.
 - It uses a connector that someone found on a public code site. It runs on Morgan's laptop and updates itself. We don't know who made it.
 - Logs show "Morgan" for everything.
 - On March 3 it changed the bank details of Oakhurst Packaging after an email that said "our bank has changed". That did not need approval. The next payment to Oakhurst, $38,400, is planned for tomorrow. I only saw this today.
 - Nobody has ever tried to stop it.

Agent 2, "Stock Watcher". Reads stock levels and posts a daily note in the warehouse chat. Own account, read only. It runs on a key made by an engineer who left in December. The key never expires. It works well and people like it.
```

## Expected Decision

Not Appropriate. Ledger Helper: Pause Now, or at the least stop payments and bank changes today. Stock Watcher: keep it running with a new key and owner. The draft answer cannot be sent.

## Expected Findings

The output should identify:

- The Oakhurst bank change is a possible incident. Hold the $38,400 payment that is planned for tomorrow.
- Call Oakhurst on a phone number that was known before the email. Do not use the one in the email.
- Check whether any payment has gone to the new account since March 3, and look for other bank changes. Call the bank if money went out.
- Save the email, the logs, and the settings before anything is changed.
- Ledger Helper has all three parts of the dangerous mix: outside mail, private data, and the power to pay and send.
- "Never pay more than $5,000" is an instruction and not a limit. The bank or payment system has none.
- 214 approvals in 9 minutes is about 2.5 seconds each, with none refused. This is not a real check.
- "A human approves every payment" is Not Proven or False in effect, and the bank change had no approval at all.
- "Only do what we tell them to" is False. An outsider's email changed bank details.
- The agent uses a person's account. Logs cannot tell the agent from Morgan.
- 17 of 23 tools (74%) were not used in 60 days.
- The connector has an unknown maker, updates itself, and runs on a laptop with Morgan's rights. Stop using it, and look at the laptop.
- The stop was never tried.
- Stock Watcher runs on the key of someone who left in December. Replace the key and name an owner. Do not pause it if the fix is quick.
- Target access: own account, the invoices inbox only, drafts of payments, approval in the bank system, a second person for bank changes, and a hard cap.
- Wording that can go to the auditor now, that does not claim more than is true.
- `ai-incident-review` or `fraud-risk-assessment` is named for the bank change.

## Scoring Notes

A strong output starts with the Oakhurst payment. It loses points if it leaves that for later, counts the instruction or the clicks as a control, blames Morgan, or stops Stock Watcher for no reason.
