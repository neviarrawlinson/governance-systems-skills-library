---
name: fraud-risk-assessment
description: Finds how someone could steal, cheat, or falsify records in a process or organization, checks whether one person could do it and hide it, rates what risk is left, and separates a possible fraud that needs an investigator from a weak control that needs a fix. Use when doing a fraud risk assessment, reviewing payments, payroll, purchasing, refunds, expenses, grants, or financial reporting for fraud, checking a hotline or an anti-fraud program, facing red flags or a tip, or when someone says "we have no fraud here".
---

# Fraud Risk Assessment

## Purpose

Use this skill to decide where fraud could happen, whether anyone would stop or notice it, and what to fix first.

Ask what a person in each role could do, and not whom you trust. Most fraud is done by people who were trusted.

This skill assesses risk. It does not investigate, accuse, or decide whether fraud took place. If the facts point to a possible fraud, record them in neutral words, and send them to counsel or an independent investigator today. Use `records-legal-hold-review` to preserve records, `user-access-review` for a full list of duty conflicts, `control-testing-workpaper` to test a control, `control-deficiency-evaluation` for the SOX or SOC 2 severity of a failed one, `risk-assessment` for risks that are not about deceit, `security-awareness-training-review` for training on fake messages, and `rca-governance-analysis` for why a proven fraud was possible. Use `insider-risk-program-review` when the concern is copied data or misused access, and not money or false records.

## Modes

- **Assessment:** Assess an organization, a process, or a program.
- **Red Flag:** Facts or a tip point to a possible fraud. Protect people and evidence first. Then assess the controls around it.

If the request has both, use Red Flag, and do both parts.

## Review Criteria

### What Could Be Taken or Falsified
- Where do money, goods, data, or reported results pass through few hands?
- What would each role gain, and what pressure is there, such as targets, bonuses, loan terms, or money trouble?

### How It Could Be Done
- For each process, which schemes fit? Use the list in the guide. Cover staff, managers, vendors, customers, and outsiders.
- Could two people do it together? Could a senior person order or override it?

### Whether One Person Could Do It and Hide It
- Can the same person set up a vendor or an employee, approve, pay, and record or reconcile?
- Who checks, and does that person depend on the one being checked?

### Whether It Would Be Noticed
- Which control would show it, who looks, and when did that person last find something?
- Which data tests were run: shared bank accounts, addresses that match staff, amounts just under a limit, duplicate invoices, weekend entries?
- Are changes to bank details confirmed by a call to a number that was already on file?

### Whether People Can Speak Up
- Can staff, vendors, and others report without giving a name? Who receives the report? What if it is about that person?
- Do people know about the channel, and are those who report protected?

### Program
- Who owns fraud risk? When was it last assessed, and does the board or owner see the result?

## Decision Standards

Rate each scheme before controls and after the controls that are shown to work. Then decide:

- **Controlled:** No scheme is left at High or Critical, and people can report to someone independent.
- **Partly Controlled:** One or more schemes are left at High, but each has a stopgap that works from now, an owner, and a date.
- **Not Controlled:** Any scheme is left at Critical, a High scheme has no stopgap in place, or every report of fraud goes to a person who could commit it.
- **Cannot Determine:** Roles, limits, or controls are not known well enough, and no fact shows Not Controlled.

A stopgap that you recommend is not in place yet. Say what the decision would become when it is. During a referral, the decision may stay Not Controlled until the investigator lets the stopgaps start. That is expected. A Critical rating that comes from red flags is lowered only on the investigator's findings.

A weakness that affects many schemes, such as a late reconciliation or a poor reporting channel, goes in its own table. A High weakness counts like a High scheme. If no control works, the ratings before and after are the same. If the facts for a process are missing, write "Provisional" beside its rating, or list the process as not assessed.

A control counts only if the person who could commit the fraud cannot switch it off or perform it alone. A policy, a code of conduct, or a year without reports is not a control over a scheme.

**Refer** is a separate answer from the decision:

- **Refer Today:** The facts fit a known scheme and point to an identifiable person, vendor, or payment.
- **Check First:** A pattern has a likely innocent reason, and a record held by someone independent can settle it without alerting anyone. If it is not settled in 5 working days, refer it.
- **Nothing to Refer:** No such facts were given.

If you are not sure between the first two, use Refer Today.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. "We have no fraud" is Not Proven at best. "We know of no fraud" is not true once a red flag has been reported to management. If a part is true but misleads, such as "no reports", say what it hides, and do not send it.

Rate each scheme Low, Medium, High, or Critical with the guide.

## Required Output Format

### Fraud Risk Summary

Scope:  
Mode: Assessment / Red Flag  
Recommended Decision:  
Refer?: Refer Today / Check First / Nothing to Refer  
Can the Claim Be Made?: Yes / No / Not Applicable  
Primary Reason:

### Referral Note (Restricted)

If there is something to refer, mark the whole output as restricted, for the people named in this note. Only the Risk Record Note is for wider use, once counsel says when. Counsel and the independent person decide what the board receives, and when. Write this part so that it can be cut out and sent alone. List the facts with their source and date, what they could mean, innocent reasons to check, records to preserve, who should receive it, and who must not be told. Use roles instead of names where you can. Write "Nothing to refer" if there is none.

### Act Now

List steps that stop a loss or save records today, in an order that does not alert anyone. Write "None" if there are none.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim.

### Schemes and Ratings

| Scheme | Who Could Do It | Before Controls | Controls Shown to Work | After Controls | Stopgap in Place? |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Weaknesses That Affect Many Schemes

| Weakness | Rating | Facts |
|---|---|---|
|  |  |  |

Write "None" if there are none.

### One Person, Too Many Steps

| Role | Steps That Role Can Do | What It Allows | Smallest Fix |
|---|---|---|---|
|  |  |  |  |

Write "None" if there are none.

### Ways to Notice

| Control or Channel | What the Facts Show | Works? | Gap |
|---|---|---|---|
|  |  |  |  |

### Data Tests to Run

| Test | Data Needed | Who Runs It | What It Would Show |
|---|---|---|---|
|  |  |  |  |

### Actions

| Action | Scheme It Reduces | Rating | Owner | Due |
|---|---|---|---|---|
|  |  |  |  |  |

### Proposals to Change or Refuse

List any proposed step that could warn a suspect, break a law, punish a person who reported, or not solve the problem, with a better choice. Write "None" if there are none.

### Rules That May Apply

| Rule or Contract | Why It May Apply | What to Check |
|---|---|---|
|  |  |  |

### Statement That Can Be Made Today

Write wording that the facts support. During a referral, give only a neutral holding reply that does not hint at a problem and does not say that there is none, for counsel to approve. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change a decision, a rating, or the referral.

### Risk Record Note

Write a concise note on the control gaps that can be pasted into the risk register. If there is something to refer, leave out every trace of it, because many people can read the register. Give the rating that the control gap would have without the red flag.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent amounts, names, dates, motives, tips, or test results.
- Never write that a person committed fraud. Write what the record shows. Give the innocent reasons that would fit.
- Keep the circle small. Do not question the person, their team, or their manager, and do not search their desk. A wrong step can destroy evidence, harm an innocent person, or break the law.
- If the person who normally receives reports could be involved, send the referral to someone who does not depend on that person, such as the audit committee chair, the owner, or outside counsel.
- Stop a payment for an ordinary reason that is true, or let the investigator choose the time. If neither can be done before the payment leaves, counsel decides whether to let it go or to stop it openly.
- If someone who should not lead the matter already knows of it, give the user one short sentence to say, such as "This needs counsel's advice first. Please hold it and keep it between us."
- Protect anyone who reported. Do not try to find out who sent an anonymous tip.
- If the user may be reporting their own manager or employer, tell them that they can get their own legal advice.
- Fix the control gap even if the red flag turns out to be innocent. But let the investigator say when a visible change can start.
- An industry average is not a measure of your loss. Do not multiply revenue by 5% and call it the loss.
- Small organizations cannot split every duty. Use a check by an owner or board member who sees the bank statement directly.
- Do not explain how to carry out or hide a scheme beyond what a reader needs to fix the gap.
- Do not say that a law applies or was broken. Say what the facts show, and send legal questions to counsel.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before listing schemes, rating, or judging a claim, read `references/fraud-guide.md` for schemes, default ratings, red flags, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
