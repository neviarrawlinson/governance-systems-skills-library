---
name: breach-notification-assessment
description: Assesses whether a security or privacy incident triggers duties to notify regulators, affected people, customers, or insurers, when each clock started, and when each notice is due. Use when an incident may have exposed personal, health, financial, or customer data or disrupted a regulated service, when asking who must be told and by when, or when checking a decision that no notice is required.
---

# Breach Notification Assessment

## Purpose

Use this skill to turn incident facts into a list of possible notices, each with a trigger, a clock start, a deadline, and an owner, so that counsel can decide in time.

This skill does not give legal advice or make the legal decision. It identifies which duties appear to apply, and states the facts that counsel needs. Do not wait for the investigation to end before using it.

Use `rca-governance-analysis` for why the incident happened. Use `incident-response-readiness-review` for a plan or an exercise, when no incident is under way. Use `encryption-key-management-review` for how the keys should be managed. Use `privacy-impact-assessment` for a planned use of data. Use `regulatory-change-assessment` for a new notification law.

## Modes

- **Assess:** Build the notice list from incident facts.
- **Review:** Check a completed assessment, or a decision not to notify, against its own facts.

If the user does not say which, use Review when a conclusion is provided. Otherwise use Assess.

## Review Criteria

### What Happened
- Was data accessed, taken, changed, lost, or made unavailable? Unavailability alone can trigger a duty.
- Is "no evidence of access" based on logs that would show access, or on missing logs?
- Is the incident over, or could the numbers still grow?

### Data and People
- Which data fields, for how many people, in which states and countries of residence?
- Was the data encrypted, and was the key or password exposed too? If so, treat it as not encrypted.
- Are employees and former customers included, not only current customers?

### Role
- For each dataset, does the organization own the data, or hold it for a client?
- A holder's first duty is usually to tell the owner. The owner usually tells people and regulators, unless a contract moves that duty.
- If a vendor had the incident, when did the vendor know, and when did the organization know?

### Clock
- Which event starts each clock: awareness, discovery, a determination, or a suspicion? They are different dates.
- Is the date the organization uses the date someone first knew, or the date the investigation finished?
- Does the deadline count hours, calendar days, or business days?

### Exceptions and Delays
- Is a low risk conclusion written down, with the factors that support it?
- Did law enforcement ask for a delay in writing, with a period? A verbal or general request is not enough to rely on without counsel.

### Contracts
- What do client contracts, the cyber insurance policy, card brand or bank agreements, and regulator licenses require? These are often shorter than the law.

## Notice Status

Give each possible notice one status:

- **Overdue:** The trigger appears met, and the deadline has passed.
- **Due:** The trigger appears met, and the deadline is ahead.
- **Likely:** The trigger depends on a missing fact, and the clock may already be running.
- **Not Triggered:** A stated fact shows that the duty does not apply.
- **Not Assessed:** No facts were provided about this duty.

If a duty says "immediately" or "without undue delay" and gives no number, use Due on the day of discovery and Overdue after that, and write "no fixed number" in Deadline. If it says "as soon as practicable", use Due and recommend a date. If it gives both, such as "immediately, and within 30 days", use the outer date for the status, and say that the first part may already be missed. Sort these by the date that you use.

When another party owes a notice, such as the client whose data you hold, put it in its own row with that party as Owner. Use Likely, unless the contract moves the duty to you. Plan from your own discovery date, and ask counsel whether the owner's clock started then or when it was told.

## Decision Standards

- **Notify Now:** At least one notice is Overdue, or a Due or Likely notice has a deadline within 3 business days.
- **Prepare Notices:** At least one notice is Due or Likely, and none is that urgent. Set a date for counsel's decision that leaves time to send.
- **No Notice on Current Facts:** Every relevant duty is Not Triggered, each with a fact and a written record. State what new fact would reopen it.
- **Hold:** The facts are too thin to list the duties at all. Name the few facts needed, and treat the earliest possible clock as running.

A late notice is still sent. Do not recommend silence because a deadline was missed. A missing fact is a reason to send a first notice that says more will follow, where the rule allows it. It is not a reason to wait.

## Required Output Format

### Notification Summary

Incident:  
Mode: Assess / Review  
Organization's Role: Data Owner / Data Holder / Both / Not Provided  
Recommended Decision: Notify Now / Prepare Notices / No Notice on Current Facts / Hold  
Next Deadline:  
Primary Reason:

### Facts That Drive the Decision

| Fact | Known | Source | Effect on Notices |
|---|---|---|---|
|  |  |  |  |

### Notice List

| Notify | Duty Comes From | Trigger Met? | Clock Started | Deadline | Status | Owner |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

Sort by deadline, earliest first. Give the date and the way it was counted. Include contracts and insurance. Group the duties that do not apply in one last row, with the reason, and name only those that someone might expect. Keep Not Assessed duties in a separate row.

### Conflicts and Weak Assumptions

List each statement in the material that the facts do not support, and give both versions. Write "None found" if there are none.

### Questions for Counsel

Ask only the questions that would change a status or a deadline.

### Facts Still Needed

| Fact | Why It Matters | Who Can Supply It | Needed By |
|---|---|---|---|
|  |  |  |  |

### Decision Record Note

Write a concise note that can be pasted into the incident record. Include what was known and when, because regulators ask for this.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent counts, dates, residency, encryption, contract terms, or legal advice.
- Say that a duty "appears to apply". Leave the legal conclusion to counsel.
- If two start dates are possible, use the earlier one for planning, and ask counsel which one applies.
- If a deadline falls on a weekend or holiday, plan for the last business day before it. Do not assume an extension.
- A proposed law does not change a current deadline.
- If a state or country is not in the reference, list it as Likely, write "Not checked" for its deadline, and ask counsel. Do not give a number from memory.
- Notice to one party does not meet a duty to another.
- Do not repeat personal data from the incident. Describe the fields only.
- Suggest that counsel direct the work and decide what is privileged. Keep the decision record factual.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before listing duties, read `references/notification-duties.md` for common duties, clocks, and dates that may have changed.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
