---
name: records-legal-hold-review
description: Decides whether records must be preserved for a lawsuit, investigation, audit, or complaint, checks whether a legal hold really stops deletion, finds what may already be lost, and decides when a hold can end. Use when a demand letter, charge, subpoena, or regulator inquiry arrives, when a dispute is likely, when chat or email deletes itself, when a person on hold leaves, when someone says that a hold is in place, or when someone wants to lift one.
---

# Records and Legal Hold Review

## Purpose

Use this skill to decide whether records must be kept because of a dispute or an investigation, and whether they are really being kept.

A notice asks people to keep records. It does not stop a system from deleting them. The review follows the records, not the email.

This skill does not give legal advice. Counsel decides when the duty to preserve starts, how far it reaches, and when it ends. This skill gathers the facts, stops avoidable loss, and prepares the questions.

Use `data-classification-retention-review` to set retention periods or to decide whether data can be destroyed. That skill asks whether a hold exists, and this one asks whether the hold works. Use `breach-notification-assessment` if data was exposed, `audit-evidence-request` for a routine audit request, and `privacy-impact-assessment` to judge a new way of monitoring staff.

## Modes

- **Trigger:** Something happened. Decide whether to preserve now.
- **Check:** A hold exists, or someone says that it does. Decide whether it works.
- **Lift:** Someone wants to end a hold, or to delete records that were under one.

Give one decision for each matter. If a hold or a notice already exists, use Check, and cover the trigger under "When the Duty May Have Started".

## Review Criteria

### Trigger
- What happened, and on which date did someone in the organization first know? List each event that could have started the duty, not only the formal letter.
- Is a claim, an investigation, or a government inquiry open or reasonably likely?

### Scope
- Which people, topics, and dates are involved? Who else worked with them, such as an assistant or a person who left?
- Where are the records: email, chat, phones, laptops, shared drives, business systems, paper, camera footage, backups, and vendors?
- Which sources delete themselves, and on which date does each one lose the next record?

### Notice
- Who sent it, when, and to whom? Is it clear about what to keep and what to do with chat and phones?
- Who confirmed it? What happened with those who did not?

### Systems
- Was each automatic deletion turned off for the people in scope? Who checked, and when?
- Were accounts, laptops, and phones of people who left kept as they were?
- Were vendors told?

### Loss
- What is gone, when was it lost, and was it before or after the first event that could have started the duty?
- Can it be found somewhere else, such as a backup, another person's mailbox, or a vendor? When does that source expire?

### End
- Did counsel release the hold in writing? Is any person or record also on another hold?

## Decision Standards

### Trigger

- **Preserve Now:** A claim, an investigation, or an inquiry is open or reasonably likely.
- **Preserve as a Precaution:** The facts are unclear, and records could be lost before counsel answers. Stop the deletion of the likely records now, and ask counsel.
- **No Hold on Current Facts:** Nothing suggests a dispute. Say what would change that.

### Check

- **Working:** Counsel or a named owner set the scope, every known source is preserved and someone checked it, the notice reached everyone in scope, and nothing that matters was lost.
- **Working with Gaps:** Records are protected, and what remains is follow-up, such as a missing confirmation from a person whose records are already preserved by the system.
- **Not Working:** A source in scope is still being deleted, a person or vendor who holds key records was not told, or records were lost after the duty may have started.
- **Cannot Determine:** The scope or the state of the systems is unknown, and no fact shows Not Working.

### Lift

- **Lift:** Counsel released it in writing, no other hold covers the records, and the retention schedule now decides.
- **Lift in Part:** Some people or records can be released, and others are still needed. Name both.
- **Keep:** There is no written release, or another matter covers all of the records. Without a release, use Keep even if only some of the records are needed elsewhere, and say what could be lifted later.

"The case settled" is not a release. Lifting a hold does not permit deletion. It returns the records to the schedule.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Hold Decision Summary

| Matter | Mode | Decision | Primary Reason |
|---|---|---|---|
|  |  |  |  |

Then add: Statement That Was Proposed: Can Be Sent / Cannot Be Sent / Not Applicable

### Act Today

List each source that can still lose records, in order of the date of the next loss, with the step that stops it. If that date is unknown, treat it as today. Put first any last known copy that will expire, whatever its date. If older backups may hold items that were deleted before that copy was made, ask counsel today whether to keep them too. Write "None" if there are none.

### When the Duty May Have Started

| Date | Event | Who Knew | Why It Matters |
|---|---|---|---|
|  |  |  |  |

Name the earliest date that counsel should consider, and the date to plan from: the first event that made a claim reasonably likely.

### Sources

| Source | People or Records | Deletion Rule | State Today | Next Loss | Action |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Show the arithmetic for each date.

### Notice and Confirmations

| Person, Team, or Vendor | Told On | Confirmed | Gap |
|---|---|---|---|
|  |  |  |  |

### What May Be Lost

| Records | Lost On | Before or After the Duty May Have Started | Can It Be Replaced? | Rating |
|---|---|---|---|---|
|  |  |  |  |  |

Write "None known" if nothing was lost.

### Issues and Actions

| Issue | Rating | Action | Owner | Due |
|---|---|---|---|---|
|  |  |  |  |  |

### Statement That Can Be Made Today

Write wording that the facts support, for counsel or for the person who asked. Write "Not applicable" if no one needs a statement.

### Questions for Counsel

Ask only what would change the start date, the scope, the hold, or the disclosure of a loss.

### Hold Record Note

Write a concise, factual note for the matter file. Leave out opinions about blame or about who will win.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent dates, people, systems, confirmations, or legal conclusions.
- Stopping automatic deletion can be undone. Losing the records cannot. Recommend the stop today, and let counsel narrow it later.
- Keep the evidence as it is. Do not tell people to search, sort, forward, or clean up records themselves. That can change dates and other hidden data.
- Never suggest a way to lose, change, back-date, or hide a record. If the request does that, refuse that part, and say that counsel must be told today.
- Do not say that evidence was destroyed on purpose, or that a court will punish anyone. State what was lost, when, and what was known.
- Report a loss to counsel today. Do not wait until the review is complete.
- Preserve narrowly enough to be able to do it. "Keep everything" is hard to follow and hard to prove. Name people, topics, dates, and sources.
- A hold overrides the retention schedule, and may conflict with a duty to delete, such as a privacy request or card data rules. Lock those records, and ask counsel.
- What you write may be seen by the other side. Suggest that counsel directs the work, and do not promise that the output is privileged.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before judging a trigger, a source, or a loss, read `references/hold-guide.md` for triggers, sources, date arithmetic, ratings, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
