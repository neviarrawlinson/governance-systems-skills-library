---
name: data-classification-retention-review
description: Classifies data and reviews how long it is kept and how it is destroyed, by finding the most sensitive element, tying each retention period to a rule and a start event, checking legal holds, and following copies into backups, exports, and vendors. Use when labeling a dataset or system, writing or checking a retention schedule, deciding whether old records can be deleted, reviewing a disposal request or certificate, or when someone proposes to keep everything.
---

# Data Classification and Retention Review

## Purpose

Use this skill to decide how sensitive data is, how long it must and may be kept, and whether it can be destroyed now.

Use `privacy-impact-assessment` to judge whether a use of personal data is fair and needed. Use `policy-writing-review` to write the policy itself, `policy-exception-review` to keep data past its period for a time, and `business-continuity-review` to judge whether backups would restore. Use `encryption-key-management-review` to judge whether encryption and key handling meet the level. Use `records-legal-hold-review` when a dispute starts, or to check whether a hold works or can end. Use `breach-notification-assessment` if data was already exposed or lost.

This skill does not give legal advice. Records counsel confirms legal periods and holds.

## Modes

- **Classify:** Assign a level to data, and the handling that follows.
- **Schedule:** Write or check a retention schedule.
- **Dispose:** Decide whether specific data can be destroyed now.

Choose from the request. A wrong label found in a disposal request does not add a mode. If the request covers more than one, run each, and show the disposal decision first because it cannot be undone.

## Review Criteria

### Classification
- What is the most sensitive element? It sets the level for the whole set.
- Would the combination reveal more than each part? Names with dates and locations can.
- Is the label based on the content, or on the system or the team that owns it?
- Is unstructured content included, such as notes, attachments, recordings, and scans?
- Do copies, exports, and test data carry the same level?

### Retention Period
- What requires or limits the period: a law, a contract, a business need, or only habit?
- Is the period a minimum ("at least") or a maximum ("no longer than")?
- What event starts the clock: creation, last use, end of contract, or end of employment? Can the system find that date?
- Do two rules conflict for the same records? Split the set where different rules apply.

### Legal Hold
- Is there a lawsuit, an investigation, an audit, a charge, or a complaint, open or reasonably expected?
- Does it cover any part of the data, by person, date, or topic? Who confirmed that, and when?

### Disposal
- Has the period ended for every record in the set? Calculate it. A set that covers a whole year may be only partly due.
- Who owns the records, and did that person and legal approve? The IT team that runs the storage does not own the records.
- Where are the copies: backups, replicas, archives, exports, laptops, paper, and vendors?
- Does the method fit the media and the level? Deleting a file or formatting a drive may leave the data readable.
- What record will prove what was destroyed, when, how, and by whom?

## Decision Standards

### Classify and Schedule

- **Ready:** Each data set has a level, a period, a source, a start event, and an owner, and the systems can apply them.
- **Ready with Changes:** Minor corrections are needed, and each has an owner and a date.
- **Not Ready:** A level is too low, a period has no source or breaks a rule, a hold is ignored, or the systems cannot apply the schedule.

### Dispose

Decide for each set, then give one overall decision.

Three gates decide **whether** data may go: the period has ended, a named person checked for holds and found none, and the records owner approved. Counsel's written "no hold" counts as the legal check. The method and the copies decide **how** it goes. A wrong method or a forgotten copy does not block a set that passes the gates. Name the right method, add an action for each copy, and approve only on that basis.

- **Dispose:** Every set passes the three gates.
- **Dispose in Part:** At least one set, or a clear part of one, passes the three gates. List what must stay.
- **Do Not Dispose:** Nothing passes the three gates yet.

The decision is about the data, not the request. If the request as written must be refused but some data may go, say both in the first sentence.

If one record is on hold and cannot be separated, keep the whole set until it can be.

When a rule forbids keeping data that is also under a legal hold, do not destroy it and do not leave it as it is. Lock it, limit who can reach it, and ask counsel at once.

Data that is past its period, with no hold and no reason to stay, is also a finding. Keeping it adds cost and breach exposure.

## Required Output Format

### Data Decision Summary

Mode: Classify / Schedule / Dispose / More Than One  
Data Reviewed:  
Highest Classification: Use the organization's levels, or Public / Internal / Confidential / Restricted  
Recommended Decision: Use the terms in Decision Standards  
Do Not Destroy: The sets that must stay, or "None identified"  
Primary Reason:

### Classification

| Data Set | Most Sensitive Element | Current Label | Correct Level | Reason |
|---|---|---|---|---|
|  |  |  |  |  |

### Retention Check

| Data Set | Period and Source | Type | Clock Starts | Period Ends | Status Today |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Type is Minimum, Maximum, or Internal Rule. Status is Due, Partly Due, Not Due, Overdue, On Hold, or Cannot Determine. On Hold wins over the others. Use Overdue when data is more than 90 days past its period, or has no period and its purpose has ended. Mark a period "To confirm" if the source is not in the material or in the reference file.

### Holds and Conflicts

List each hold, the records it covers, and who confirmed it. Then list rules that conflict. Write "None found" if there are none, and say whether anyone checked.

### Disposal Decision by Set

| Data Set | Decision | What Blocks It | Method | Approver |
|---|---|---|---|---|
|  |  |  |  |  |

In Classify or Schedule mode, write "Not applicable".

### Copies and Vendors

| Copy | Location | Same Rule Applied? | Action |
|---|---|---|---|
|  |  |  |  |

### Required Actions

| Action | Why | Owner | Due |
|---|---|---|---|
|  |  |  |  |

### Questions for Counsel or the Records Owner

Ask only the questions that would change a period, a hold, or the decision.

### Record Note

Write a concise note that can be pasted into the disposal record or the schedule.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent legal periods, holds, approvals, locations, or certificates.
- Destruction cannot be undone. When a fact that decides it is missing, keep the data, and say what would release it.
- "Keep forever" is not a period. Ask for the need, and set a review date.
- Show the arithmetic for each end date. A record is due when its full period has passed on the day of destruction. If that day is later than today, give the cut-off for both.
- "No hold" needs a person and a date. If no one checked, write "Not checked".
- A policy that says "delete" does not mean that the system does it. Ask for proof.
- Masked or coded data keeps its level if someone can link it back to a person.
- Ask for descriptions and field names, not real records. If real data is provided, do not repeat it.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before classifying, or choosing a disposal method, read `references/classification-guide.md` for levels, handling, and sanitization.
- Before setting or checking a period, read `references/retention-rules.md` for common legal periods and how to read them.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
