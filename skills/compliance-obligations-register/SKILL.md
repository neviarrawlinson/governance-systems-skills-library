---
name: compliance-obligations-register
description: Builds and checks a list of everything an organization must do under laws, contracts, licenses, orders, insurance, and standards, with a calendar of due dates, an owner, and proof for each, and finds duties that are missing, late, wrongly dated, or marked done without proof. Use when building or reviewing a compliance obligations register, compliance calendar, regulatory filing list, or contract commitments list, when an owner leaves, before a yearly certification to a regulator, or when someone says "we are meeting all our obligations" or "everything is green".
---

# Compliance Obligations Register and Calendar

## Purpose

Use this skill to find out what the organization must do, by when, who does it, and whether there is proof that it was done.

A register fails quietly. A duty that nobody wrote down never turns red. So look first for what is missing, then at the dates, and last at the colors.

This skill does not give legal advice or decide which laws apply. It lists what appears to apply, and sends open questions to counsel. Use `regulatory-change-assessment` for one new or changed rule, `breach-notification-assessment` for notices after one incident, `vendor-contract-security-review` for the terms of a contract that you are about to sign, `control-framework-mapping` to match controls to a framework, `control-evidence-quality-check` to review one set of proof in depth, `audit-finding-remediation` for a duty that was missed and needs a plan, and `data-classification-retention-review` for how long to keep records.

## Modes

- **Build:** Make a register from contracts, rules, and notes.
- **Review:** Check a register, a calendar, or a statement that rests on it.

If a register is provided, use Review, and add the missing duties to it.

## Review Criteria

### What Is Missing
- Does it cover each source: laws and rules, regulators' orders and promises to them, licenses and permits, customer contracts, insurance policies, standards that you chose or that a contract requires, and your own public promises?
- Do other records point to a duty that is not listed, such as a breach log, a contract, or a policy condition?

### What It Really Says
- Is the duty taken from the official text or the signed contract, with the section? Or from memory?
- Is it a law, a contract duty, or a good practice that someone called a law?
- Does it still apply? Who confirmed that, and when?

### Dates
- Is the due date fixed, or counted from an event? What starts the clock?
- Count it again from the source. Check leap years, weekends, and what "within" and "each year" mean.
- How long does the work take, and is there an internal date before the due date?

### Owners
- Is the owner a person who still works here and knows about it? Is there a backup?
- Does the owner both do the work and mark it as done?

### Proof
- What shows that it was done, on what date, for which period, and is that proof for this cycle and not the last one?
- For a statement to a regulator, do the facts support every part of it?

### Conflicts
- Do two duties cover the same thing with different limits? Which one is stricter?

## Decision Standards

For the register as a whole:

- **Reliable:** Every source was searched, each due date was checked against its source, each owner is in place, and "done" is backed by proof for this cycle.
- **Reliable with Exceptions:** The gaps are known and listed, none is rated Critical or High, and each has an owner and a date.
- **Not Reliable:** A duty is missing, wrongly dated, or marked as done without proof, and it is overdue, or is due within 30 days, or could cost a license, a main contract, or a false statement to a regulator.
- **Cannot Determine:** The register or its sources were not provided, and no fact shows Not Reliable.

For each duty, give one status: **Met** (with proof), **Not Proven** (said to be done, without proof), **On Track**, **At Risk**, **Overdue**, or **To Confirm** (it may not apply).

- **Met** covers the latest cycle that has come due. If the next cycle is open, write "Met for 2027", and give its next date.
- **On Track** needs a fact, such as work that has started and enough time to finish. A future date alone is not a fact.
- An old task with no legal deadline, such as an analysis that must be kept up to date, is **Overdue** against the organization's own cycle if it has one. Say that the date is its own.
- **At Risk** means that it is due within 30 days and not started, or has no owner, or the work will not fit the time left, or a fact stands against it.
- **Not Proven** also covers a later duty with an owner and a date but no plan.
- **To Confirm** is for duties that may not apply. If it probably applies and may already be late, say so beside the status, and put it under Act Now.

Rate each gap Critical, High, Medium, or Low with the guide.

### Statements and Certifications

A yearly certification is a statement of fact about a past period. Compare it with open findings from that period. If they conflict, do not mark it On Track. Say which other form or wording the rule offers, and send it to counsel.

Judge a claim in parts: **True**, **True in Part**, **False**, or **Not Proven**.

## Required Output Format

### Register Summary

Scope:  
Mode: Build / Review  
Recommended Decision:  
Can the Statement Be Made?: Yes / No / Not Applicable  
Overdue:  
Due in the Next 30 Days:  
Primary Reason:

### Act Now

List duties that are overdue or due within 30 days and not on track, in order of date, with the first step for each. Add any draft statement or certification that must stop today, whatever its due date. Write "None" if there are none.

### Statement Check

| Part of the Statement | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no statement.

### Obligations Register

| Ref | Duty | Source and Section | Type | Applies? | How Often | Next Due | Owner | Proof for This Cycle | Status |
|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |

For Type, use Law, Order, Contract, License, Insurance, Standard, or Internal. Add missing duties with the reference "New".

### Date Checks

| Ref | Date in the Register | Rule for Counting | Correct Date | Internal Date |
|---|---|---|---|---|
|  |  |  |  |  |

Count every date again. List here only those that were wrong, that fall on a weekend, or that are due within 90 days, and show the count.

### Gaps

| Ref | Gap | Rating | Fix | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Calendar

| Internal Date | Due Date | Duty | Owner |
|---|---|---|---|
|  |  |  |  |

Put overdue duties first. Then cover the next 90 days, or the period that the user asks for. If an internal date has already passed, write "Now".

### Duties to Confirm or Remove

List duties that may not apply, with the fact that would settle it and who should confirm it. Do not remove a duty yourself. Write "None" if there are none.

### Questions for Counsel

Ask only questions that would change a duty, a date, or a statement.

### Statement That Can Be Made Today

Write wording that the facts support. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change the decision, a status, or a date.

### Register Record Note

Write a concise note that can be pasted into the register's change log.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent duties, sections, dates, penalties, owners, or proof. If you know of a duty that the material does not show, add it as "To Confirm", and say why it may apply. Add at most five, those that would hurt most if missed. Mark a section that you give from memory as unverified. A duty that the user's own papers prove does not count toward the five.
- If you look up a rule, use the official source, and give the link and the date. If you cannot, say that the date needs checking.
- When a fixed due date falls on a weekend or a holiday, plan for the last working day before it. Do not assume that it moves to Monday.
- When a duty is late, do it now and say that it is late. Do not hide it, and do not give it an earlier date. Ask counsel whether to tell someone.
- Report counts, and not only colors. "7 of 9 with proof" is useful. "Green" is not.
- A percentage of listed duties says nothing about duties that are not listed.
- If an owner has left, recommend a temporary owner today, by role if you have no name, and list everything that person owned.
- Keep the register short. One row for one duty. Link to the contract, and do not copy it.
- Do not say that a law was broken. Say what the record shows.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before counting dates, rating gaps, or adding duties, read `references/obligations-guide.md` for sources to search, counting rules, ratings, and common recurring duties.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
