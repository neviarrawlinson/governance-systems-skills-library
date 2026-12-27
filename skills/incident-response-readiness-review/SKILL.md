---
name: incident-response-readiness-review
description: Reviews incident response plans, playbooks, and tabletop exercises by checking who can declare and decide, whether contacts and the plan work when systems are down, whether notice deadlines are right, what an exercise proved, and whether earlier actions were fixed. Also designs exercises. Use when approving or updating an incident response plan, planning or reporting a tabletop or other cyber exercise, answering a regulator, auditor, or insurer about testing, or when someone says that the plan was tested and passed.
---

# Incident Response Readiness Review

## Purpose

Use this skill to decide whether an organization could respond to a serious incident, and what its plan and exercises prove.

A plan shows intention. A tabletop exercise shows whether people know what to decide. Neither shows that tools, backups, or phone numbers work.

This skill is for preparation. If an incident is happening now, or data may be exposed, stop and use `breach-notification-assessment` and the organization's own plan. Use `rca-governance-analysis` for the cause of a past incident, `business-continuity-review` for whether a service can be recovered within its targets, and `security-logging-monitoring-review` for whether an attack would be noticed at all.

## Modes

- **Plan:** Review a plan or playbook.
- **Exercise Result:** Review an exercise that was held, and what may be said about it.
- **Exercise Design:** Prepare an exercise.

If a plan and an exercise are both provided, review both and give one decision.

## Review Criteria

### Authority
- Who can declare an incident, take a key system offline, approve a ransom decision, and speak in public? Who decides if that person cannot be reached?
- Are severity levels defined, with a trigger and a time for each step up?

### People and Contacts
- Do the roles cover technology, security, legal, privacy, communications, HR, the business owner, and an executive?
- Were contact details checked? Is there cover at night and on holidays?
- Are outside helpers ready: forensic firm, counsel, insurer, key vendors? Are the contracts current, and does the insurer have to approve the firm?

### When Systems Are Down
- Can people open the plan if the network, email, or sign-in is down?
- Is there another way to talk that an attacker in the email system cannot read?

### Steps and Evidence
- Are there playbooks for the likely cases, such as ransomware, a stolen account, a vendor breach, and data theft?
- Do they say how to contain the incident without destroying evidence?

### Notice
- Does the plan list each notice duty, its clock, and its owner? Are the deadlines right? Compare them with the rules that apply.

### Exercises
- What type was it, who took part, and which critical roles were absent?
- Was the scenario realistic, and did the players see it in advance? Who ran it, and did they write the plan?
- What was measured, against which target? What went wrong?
- Is there a report with findings, owners, and dates?

### Learning
- Are actions from earlier exercises and incidents closed with proof? Did a finding come back?
- Was the plan updated after the exercise, after an incident, and after a major change?

## Decision Standards

- **Ready:** The authority to act is clear and has a deputy, the plan and contacts can be used when systems are down, notice deadlines are right, an exercise within the last 12 months included the critical roles, and no High issue is open.
- **Ready with Actions:** The plan can be used today. Only Medium and Low issues are open, or a High issue has a stopgap that works now. Each has an owner and a date.
- **Not Ready:** In a serious incident, the plan would probably fail or cause a missed legal deadline. Any one of these is enough, unless a working stopgap is already in place (one that you recommend does not count yet): nobody has clear authority to contain, the plan or contacts cannot be reached when systems are down, a notice deadline that applies is wrong or missing, or a High finding came back from an earlier exercise and is still open.
- **Cannot Determine:** The plan, or the record of the exercise, was not provided, and the facts at hand do not already show Not Ready.

In Exercise Design mode, use **Ready to Run**, **Ready with Changes**, or **Not Ready to Run**. Not Ready to Run means that the exercise has no objective that can be observed, that a role it is meant to test will be absent, or that it could harm a live system.

A decision of Not Ready does not mean that an exercise failed. An exercise that finds problems did its job. Judge the readiness, not the event.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Readiness Summary

Organization and Plan:  
Mode: Plan / Exercise Result / Exercise Design  
Exercise: Type, date, and scenario, or "None provided"  
Recommended Decision:  
Nearest Deadline: The next external or legal date. Overdue actions go under Earlier Actions.  
Primary Reason:

### Plan Check

| Area | What the Plan Says | What the Facts Show | Result |
|---|---|---|---|
|  |  |  |  |

Cover authority, contacts, use when systems are down, playbooks, outside helpers, and evidence. Use Works, Partly, Does Not Work, or Not Provided.

### Notice Deadlines

| Duty | Plan Says | Rule Says | Result |
|---|---|---|---|
|  |  |  |  |

List only rules that the facts show may apply. Mark the ones that counsel must confirm.

### What the Exercise Showed

| Objective or Step | Target | Actual | Result |
|---|---|---|---|
|  |  |  |  |

Show the arithmetic for times and attendance.

### What the Exercise Did Not Prove

List each capability that people may assume was tested and was not.

### Earlier Actions

| Action | Due | Status | Proof | Came Back? |
|---|---|---|---|---|
|  |  |  |  |  |

### Issues and Actions

| Issue | Rating | Action | Stopgap Now | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Statement That Can Be Made Today

Write wording that the facts support, for the audience that asked. Write "Not applicable" if no one needs a statement.

### Next Exercise

Give the type, scenario, critical roles, two to four objectives that can be observed, and a proposed date.

### Missing Information

List only what could change the decision or a rating.

### Readiness Note

Write a concise note that can be pasted into the plan's record or the audit file.

### Recommended Next Action

Provide one clear next action and who should take it.

## Exercise Design Mode

Use the same headings. Put the draft design in Next Exercise, and add a timeline of events ("injects") with the time, what the players learn, the decision it should force, and what the observer records. In the headings about results, write "Not yet run". Base the scenario on the organization's own systems and open findings. Tell players the date and the rules, and not the story.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent roles, times, attendance, findings, contracts, or notice duties.
- "Passed" is not a useful result for a tabletop. Say what was tested, who took part, and what was found.
- Silence in the record is a gap. If no report exists, say what notes the result rests on.
- Count attendance by critical role, not by number of people. One person can hold two roles, and an observer is not a player. If a role holder ran the session, count the role as present, and say that it was not tested as a player.
- Do not say that a legal testing duty was met or missed. State the facts, and send the question to counsel.
- An exercise held now cannot count for a year that has ended. Say so if a filing covers a past year.
- If nobody holds the authority to contain, recommend that the chief executive names the person and a deputy.
- If a reader may take part in the next exercise, give the scenario type only, and send the details to the facilitator.
- Do not advise whether to pay a ransom. State who decides, and that counsel, the insurer, and law enforcement should be involved.
- Keep actions that work today apart from longer ones. A printed contact list can close a gap this week.
- Do not put live passwords, home addresses, or private phone numbers in the output.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before judging a plan, an exercise, or a deadline, read `references/readiness-guide.md` for exercise types, ratings, plan contents, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
