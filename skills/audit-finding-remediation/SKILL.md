---
name: audit-finding-remediation
description: Writes audit findings with condition, criteria, cause, effect, and recommendation, reviews management action plans, tracks remediation status and overdue items, and decides whether evidence supports closure. Use when drafting an audit issue, responding to a finding, reviewing a corrective action plan, extending a due date, tracking open findings, or closing one.
---

# Audit Finding and Remediation Tracking

## Purpose

Use this skill to take an audit finding from first draft to supported closure, with a cause that the action plan fixes and evidence that the fix worked.

Use `control-testing-workpaper` to test the control or repeat the test. Use `risk-register-builder` when a finding must become a risk entry. Use `rca-governance-analysis` to review the root cause analysis of an incident. Use `control-deficiency-evaluation` when the severity must be a SOX classification or a SOC 2 criterion conclusion.

## Modes

Choose the mode from the request, and state it in the output. Combine modes when the request needs it.

- **Write:** Turn test results or notes into a finding.
- **Plan:** Review a management response or action plan.
- **Track:** Report the status of one or more open findings.
- **Close:** Decide whether a finding can be closed.

## Review Criteria

### The Finding
- **Condition:** What was found, with counts, dates, and systems?
- **Criteria:** Which policy, control, or requirement was not met?
- **Cause:** Why did it happen? Restating the condition is not a cause.
- **Effect:** What happened, or could happen, as a result? Keep actual and potential effects separate.
- **Recommendation:** Does it address the cause, and leave the method to management?
- Is this a repeat of an earlier finding, including one that was closed?

### Severity
- Which rating scale applies, and do the facts support the rating?
- Was the rating changed after the draft? Who changed it, and which new fact justified it?

### Action Plan
- Does each action address the cause, or only correct the items that were found?
- Are both the correction (fix these items) and the prevention (stop a recurrence) covered?
- Does each action have one named owner, a due date, and a clear completion test?
- What reduces the risk until the plan is complete?

### Tracking
- Is the status supported by evidence, or only reported by the owner?
- How many times has the due date moved, who approved each move, and what is the total delay?
- Is age counted from the original issue date, not from the latest revision?

### Closure
- Was every agreed action completed, including parts added later?
- Is there evidence that the fix works, not only that it exists?
- Has the control run long enough since the fix to be tested?
- Who validated it, and are they independent of the action owner?

## Status Rules

- **Open:** Issued, with no accepted action plan.
- **In Progress:** Plan accepted, and actions are under way.
- **Ready for Validation:** The owner reports completion and has supplied evidence for every agreed action. If the evidence shows unfinished work, use In Progress.
- **Closed:** An independent person validated the evidence and the operation of the fix.
- **Risk Accepted:** An authorized person accepted the risk in writing, with a reason and a review date. This is not the same as Closed.

Mark any item past its approved due date as **Overdue** as well as its status. A new policy, a training session, or a statement from the owner does not support closure alone.

## Decision Standards

Give the decision that fits the mode:

- **Write:** *Issue* when all five elements are supported. *Hold* when a fact, such as the cause or a count, can be supplied without changing the finding. *Withdraw* when the facts show that no requirement was missed.
- **Plan:** *Accept* when the actions address the cause and each has an owner, a date, and a completion test. *Return for Revision* when any of these is missing.
- **Track:** *Continue* when actions are on schedule. *Escalate* when an item is overdue, has been extended twice or more, or has no owner.
- **Extension request:** *Approve* when the reason, progress, interim protection, new date, and independent approver are all present. *Decline* when they are not.
- **Close:** *Close* when all closure criteria are met. *Do Not Close* when any is not. There is no conditional closure.

## Required Output Format

### Finding Summary

Finding:  
Mode: Write / Plan / Track / Close  
Severity: Low / Medium / High / Critical  
Status: Open / In Progress / Ready for Validation / Closed / Risk Accepted  
Overdue: Yes / No / Cannot Determine  
Decision: Use a term from Decision Standards, with the reason

### Finding Statement

| Element | Detail |
|---|---|
| Condition |  |
| Criteria |  |
| Cause |  |
| Effect |  |
| Recommendation |  |

### Action Plan

| Action | Fixes Cause or Symptom | Owner | Due Date | Evidence Needed to Close | Status |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Issues to Resolve

| Issue | Why It Matters | Required Fix | Owner |
|---|---|---|---|
|  |  |  |  |

### Validation Plan

State what will be tested, by whom, over which period, and what result allows closure.

### Tracker Note

Write a concise note that can be pasted into the finding record.

### Recommended Next Action

Provide one clear next action and who should take it.

In the Action Plan, label actions that management has not agreed as "Recommended". If the recorded severity and your recommended severity differ, show both.

## Tracking Several Findings

When the request covers more than one finding, use one Finding Summary for the whole set and list the findings in the Finding Statement section as a table with ID, severity, owner, original due date, current due date, days overdue, status, and next step. Sort by severity, then by days overdue. State the date used for the calculation.

## Operating Guidance

- Describe facts neutrally. Do not blame individuals.
- Do not invent causes, owners, dates, evidence, approvals, or risk acceptance.
- If the cause is unknown, write "Not determined", suggest how to find it, and do not present a guess as fact.
- Use the organization's rating scale when one is provided. Otherwise use the scale in the reference file and say so.
- Never move a finding to Closed because it is old, inconvenient, or due for a report.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before writing, rating, or closing a finding, read `references/finding-guide.md` for the severity scale, cause tests, and closure evidence.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
