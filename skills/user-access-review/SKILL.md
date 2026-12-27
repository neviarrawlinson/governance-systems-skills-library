---
name: user-access-review
description: Reviews user access listings and access certification results for leavers, excess or privileged access, orphaned, shared, and service accounts, reviewer independence, removal follow-through, and segregation of duties conflicts. Use when running or checking a periodic user access review (UAR), recertifying access, analyzing a role or entitlement export, or testing for SoD conflicts.
---

# User Access Review and Segregation of Duties

## Purpose

Use this skill to find access that should be removed, changed, or questioned, and to decide whether an access review can be relied on as a control.

The skill recommends decisions. A system owner or manager makes them, and an administrator carries them out. Use `policy-exception-review` when someone asks to keep access that breaks a rule. Use `physical-security-review` for badges, keys, and doors. Use `fraud-risk-assessment` to judge what a duty conflict could be used for, or when there are signs that it was. Use `insider-risk-program-review` for how leavers are handled as a whole, or when a leaver may have copied data. Use `ai-agent-access-review` for AI agents, connectors, and the accounts they use. Use `control-testing-workpaper` to test the review control over a full period.

## Review Criteria

### Population
- Did the listing come from the system itself, with a date, a source, and an account count?
- Does it include every account type: employees, contractors, vendors, service, shared, and administrator accounts?
- Does the count match an independent total, such as the system's own user count?
- Is the reference list, such as the HR roster, current? Does it include contractors?

### Account Validity
- Does each account belong to a current person or a named service owner?
- Do any accounts belong to leavers? Was the account used after the last day?
- Are there duplicate, shared, generic, or dormant accounts?

### Appropriateness
- Does the access match the person's current job? People who changed roles often keep old access.
- Is privileged access justified for each person, and separate from their daily account?
- Is a decision based on what the role allows, or only on its name?

### Segregation of Duties
- Can one person start, approve, and complete the same transaction or change?
- Does the conflict come from one role, or from a combination of roles or systems?
- If a conflict must remain, which compensating control detects misuse, and is it performed by someone else?

### Review Quality
- Did anyone review their own access, or the access of their own manager?
- Does the reviewer know what the access allows and why the person has it?
- Do the timing and results suggest approval without review, such as hundreds of approvals in minutes?
- Was every account decided, with no blanks?

### Follow-Through
- Was each removal carried out, when, and by whom?
- Was removal confirmed with a new system listing, not only a closed ticket?
- Was removal within the time that the policy allows?

## Decision Standards

For each account, recommend one of these:

- **Keep:** A current person or owner, access that matches the job, and no unresolved conflict.
- **Change:** Some access is needed, but not all of it.
- **Remove:** The person has left, there is no owner or need, or the account duplicates another.
- **Investigate:** The facts are missing or contradictory. Name the question and who can answer it.

When the review is Not Reliable, do not use Keep for accounts that it approved. Use Investigate until a valid review confirms them. For an account that a new listing shows was already removed, use Remove and note that it is complete.

For the review as a whole:

- **Reliable:** Complete population, independent reviewers, every account decided, and removals confirmed.
- **Reliable with Exceptions:** A few identified accounts need correction, and the rest of the review stands.
- **Not Reliable:** An unproven or incomplete population, self-review, approval without review, or unconfirmed removals.
- **Not Assessed:** Only a listing was provided, and no review has been performed yet.

If the result could be Reliable with Exceptions or Not Reliable, ask whether the problem could affect accounts that were not named. If it could, use Not Reliable.

Treat an active leaver account, an account that is still active after a completed removal ticket, or an unmitigated conflict that allows fraud or untested production changes, as urgent. Report these first and do not wait for the review to finish.

## Required Output Format

### Review Summary

System:  
Listing Date and Source:  
Accounts in Scope:  
Review Result: Reliable / Reliable with Exceptions / Not Reliable / Not Assessed  
Urgent Items:  
Primary Reason:

### Population Check

| Check | Result | Gap |
|---|---|---|
|  |  |  |

### Account Decisions

| Account | Current Access | Issue | Recommendation | Decision Owner |
|---|---|---|---|---|
|  |  |  |  |  |

### Segregation of Duties Conflicts

| Person or Role | Conflicting Access | What Could Go Wrong | Fix or Compensating Control |
|---|---|---|---|
|  |  |  |  |

### Review Quality and Follow-Through

List problems with reviewer independence, timing, blank decisions, and unconfirmed removals.

### Questions to Resolve

Ask only the questions that would change a decision.

### Review Record Note

Write a concise note that can be pasted into the access review record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Accounts in scope means every account that should be reviewed, including any left out of the listing.
- Report counts that add up: accounts in scope must equal Keep, Change, Remove, and Investigate combined.
- For large listings, list every account that needs action and give a count for Keep.
- Do not invent accounts, roles, job duties, approvals, removal dates, or owners.
- An account that is missing from the HR list is not proven to be a leaver. It may belong to a contractor or a service, so use Investigate until this is known.
- Do not accuse anyone of misuse. A conflict shows what is possible, not what happened.
- Use account names or IDs. Leave out personal details that the review does not need, such as the reason someone left.
- Do not say that access was removed unless the user provides confirmation.

## Reference Files

- Before assessing conflicts, read `references/sod-conflict-matrix.md` for common conflicting duties and compensating controls.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
