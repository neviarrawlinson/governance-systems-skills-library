---
name: board-risk-reporting
description: Drafts and checks cyber, technology, and compliance risk reports for a board or board committee by tracing every figure to its source, comparing risks with the board's appetite, testing trends, following up earlier promises, and stating the decision that directors must make. Use when preparing or reviewing a board paper, audit or risk committee deck, or CISO annual report, when someone wants to mark a risk green or leave out bad news, or when a regulator expects written reports to the board.
---

# Board Risk Reporting

## Purpose

Use this skill to give directors a short, true account of the risks that matter, and a clear request for what only they can decide.

Use `executive-grc-summary` for an update to management, and `governance-metrics-summary` to turn raw counts into measures. This skill checks those results before they reach a board. Use `risk-assessment` when a risk has not been rated yet, `breach-notification-assessment` for notices after an incident, and `control-deficiency-evaluation` for the severity of a financial control failure.

This skill does not give legal advice, and it does not decide whether an incident is material to investors.

## Modes

- **Draft:** Write the paper from source records.
- **Review:** Check a draft against its source records. Then provide corrected text.

If the user does not say which, use Review when a draft is provided. Otherwise use Draft.

## Review Criteria

### Audience and Decision
- Which board or committee, on what date, and when are papers due?
- What must directors decide, approve, or accept? Is it on the first page?

### Truth
- Can each figure be traced to a record with a date and a full population? What does it leave out?
- Does the headline agree with the worst facts in the register, the incident log, and the audit findings?
- Was anything left out that a careful director would want to know? Did anyone ask for that?

### Risk Against Appetite
- What limit did the board set? Which risks are above it today, for how long, and who allowed that?
- Is a color or an average hiding a High or Critical risk?

### Trend
- Did the method, the scope, or the group change between two periods? If so, the change is not a trend.

### Follow-Up
- What was promised at earlier meetings? Is it done, with proof?

### Plain Meaning
- Does each risk say what could happen to customers, services, money, or legal duties?
- Are money figures ranges with a source?

### Handling
- Does the paper hold details that would help an attacker, names of staff, or legal advice that should be marked and sent separately?
- Does it agree with what the organization tells investors, regulators, insurers, and customers?

## Decision Standards

- **Ready to Present:** Every figure traces to a record, the headline matches the worst risk, each risk above appetite is shown, and the request is clear.
- **Ready with Corrections:** There are errors in wording, scope notes, or layout, but none changes what a director would conclude or decide.
- **Not Ready:** A false or unsupported figure, a missing risk above appetite, a missing serious incident, or a missing request would mislead directors.

In Review mode, the decision is about the draft that was provided. The corrected paper is separate. Above it, list what must be confirmed before it is sent, such as counsel's check of how an incident is worded.

The deadline for papers never turns Not Ready into Ready. If time is short, send a shorter paper that is true, and say what is still being checked.

**Urgent matter:** Some facts cannot wait for the meeting. Set this to Yes if a serious incident is open and directors do not know, if a Critical risk has no accepted plan, or if a legal decision that needs the board is due first. Say who should tell the chair, and when. By default, that is the general counsel with the report's owner, on the same day.

## Required Output Format

### Board Report Check

Report and Meeting:  
Mode: Draft / Review  
Papers Due:  
Recommended Decision: Ready to Present / Ready with Corrections / Not Ready  
Urgent Matter Before the Meeting: Yes / No, and what it is  
Decision Needed From the Board:  
Primary Reason:

### Claim Check

| Claim in the Draft | Source Record | True? | Problem | Corrected Wording |
|---|---|---|---|---|
|  |  |  |  |  |

Use Yes, Partly (true for a smaller group than it says), No (a record contradicts it), or Not Shown (no record settles it). Problems that are not claims go under Handling Notes. In Draft mode, list the figures that you used and their sources.

### Risks Above Appetite

| Risk | Residual | Board Limit | Since | Owner | Plan and Date | Who Allowed It |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Left Out of the Draft

List each fact that directors need and why. In Draft mode, list what you could not include and why.

### Earlier Commitments

| Commitment | Due | Status Today | Evidence |
|---|---|---|---|
|  |  |  |  |

### Board Paper

Write the paper itself, in one page or less (about 450 words), with these parts in this order: headline, decision requested with options and costs, risks above appetite, what changed since the last report, commitments, and what is not yet known. A director must be able to read it without the rest of this output.

### Questions Directors May Ask

List three to five questions, each with an answer from the records or "Not known", and who will find out.

### Handling Notes

State what to remove, what to mark as confidential, what goes through counsel, and any conflict with a public or regulatory statement.

### Missing Information

List only what could change the headline, a rating, or the decision.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent figures, risks, incidents, costs, approvals, or appetite limits.
- The overall status is never better than the worst risk above appetite. Do not average risk ratings. They are ranks, not measurements.
- If there is no stated appetite, say so, show every High and Critical risk, and ask the board to set a limit.
- "Not material" is a legal conclusion. If it has not been made, write that the assessment is under way.
- If someone asks to leave out a material fact, do not do it. State the fact plainly, record that it was contested, and recommend that the report's owner raise it with the general counsel or the committee chair. Record it under Left Out of the Draft. Describe the request by role, without guessing at motives.
- The Board Paper names the fact, not the person who wanted it left out.
- Give options with a cost, a time, and the risk that remains. Include doing nothing. Recommend one if the records support it, and label it as management's recommendation to confirm.
- If the work leaves a risk above the limit for months, ask the board to accept that period too, with interim protection.
- If a risk above the limit has no options on record, ask for a dated plan and an interim decision. Do not invent options.
- If the paper goes to a committee, and the limit can be changed or exceeded only by the board, ask the committee to recommend the decision to the board.
- Give the board risks and choices, not a list of tasks. Name what belongs in an appendix under Handling Notes, and write the appendix only if asked.
- Tell good news too, if it is supported.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before checking claims or writing the paper, read `references/board-reporting-guide.md` for status rules, tests for figures, page layout, and rules on board reports.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
