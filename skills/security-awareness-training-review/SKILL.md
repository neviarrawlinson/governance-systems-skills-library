---
name: security-awareness-training-review
description: Reviews and plans security awareness and role-based training by checking who should be trained against who was, recalculating completion, testing whether phishing results can be compared, linking content to real incidents and high-risk roles, and separating attendance from changed behavior. Use when reporting training completion or phishing simulation results, when an auditor or regulator asks for training evidence, when planning next year's program, or when someone claims that training is working.
---

# Security Awareness Training Review

## Purpose

Use this skill to decide whether a training program reaches the right people, covers the risks that they face, and changes what they do.

Completion shows that people attended. It does not show that they behave differently. Keep the two apart in every conclusion.

Use `control-testing-workpaper` to test the training control over an audit period, `rca-governance-analysis` for why one incident happened, and `policy-writing-review` for the training policy itself. Use `board-risk-reporting` to put the result in front of a board.

## Modes

- **Review:** Judge a program that is running, or a report about it.
- **Plan:** Build or check a training plan before it starts.

If the user does not say which, use Review when results are provided. Otherwise use Plan.

## Review Criteria

### Who Should Be Trained
- Who has an account or handles data: employees, contractors, temporary staff, executives, and directors?
- Does the assigned list match HR and account records? People who were never assigned do not appear as overdue.
- Did new staff finish before they got access, or within the period that the policy sets?

### Completion
- How many of the people who **should** be trained finished, and how many finished on time?
- Who is missing? Administrators and people who move money matter more than the percentage.

### Content
- Does the content match current risks, recent incidents, and the organization's own rules? When was it last changed?
- Do people with special duties get training for those duties: administrators, developers, finance, help desk, executives, and those who handle health or card data?

### Behavior
- Which measures show what people do, such as reports of suspicious messages, time to the first report, and repeated mistakes?
- Can two phishing tests be compared? Check the difficulty of the message, the group, the season, and the number delivered.
- Do real incidents agree with the test results?

### Fairness
- Would the program stop people from reporting mistakes? Public naming and pay cuts often do.
- Were legal, HR, and any works council or union consulted before results are used about a person?

### Evidence
- Does a record show who, what version, when, and the result? Does it cover people who have left?

## Decision Standards

In Review mode, choose one for the program:

- **Effective:** The list of people is reconciled, on-time completion meets the target, each high-risk role had training for its duties, and comparable measures show good or better behavior.
- **Improve:** There are gaps, but none of the Not Effective conditions applies.
- **Not Effective:** At least one of these is true. A group that a law or contract requires to be trained was left out. A high-risk role had no training for a risk that has already caused an incident. Fewer than 80% of the people who should be trained have finished by the review date, late or not. Leave out only people whose due date has not passed. Comparable measures show that behavior is getting worse.
- **Cannot Conclude:** The facts are too incomplete to choose any of the above.

If known facts already meet a Not Effective condition, use it even when other facts are missing.

In Plan mode, choose one:

- **Ready:** The plan covers every group, each main risk, dates, owners, and measures.
- **Ready with Changes:** The plan can start on time if named changes are made.
- **Not Ready:** A required group or a main risk is left out, or nobody owns the plan.

Use the organization's completion target. If there is none, use 95% on time, and say that it is a default.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Training Review Summary

Program and Period:  
Mode: Review / Plan  
Completion Reported:  
Completion Recalculated: Finished, and finished on time, as a share of the people who should be trained  
Recommended Decision:  
Can the Report Be Used As Written?: Yes / Yes with Corrections / No / Not Applicable  
Primary Reason:

### Who Was Covered

| Group | Should Be Trained | Assigned | Finished | On Time | Gap |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Show the arithmetic. Show high-risk roles inside a group on a separate line marked "of which", and do not add them to the total. In Plan mode, use planned numbers and dates.

### Roles and Content

| Role or Risk | Training Provided | Related Incident | Enough? | Change Needed |
|---|---|---|---|---|
|  |  |  |  |  |

### Behavior Measures

| Measure | Earlier | Latest | Comparable? | What It Shows |
|---|---|---|---|---|
|  |  |  |  |  |

### Claim Check

| Claim | Supported? | Why | Wording That Can Be Used |
|---|---|---|---|
|  |  |  |  |

Include stated intentions, such as a penalty, and say whether to go ahead. In Plan mode, check the promises in the plan. If the user is about to send a report, end with one combined statement that can be sent.

### Issues

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Rules That May Apply

List only rules that the facts point to, what each one asks, and the fact that counsel must confirm.

### Missing Information

List only what could change the decision or a rating.

### Training Record Note

Write a concise note that can be pasted into the program or audit record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent head counts, completion records, click rates, incidents, or targets.
- Do not count one person in two groups. If groups may overlap, say so and give a range.
- If on-time figures are not provided, write "Not provided". Do not treat finished as on time.
- A lower click rate proves nothing if the later message was easier or went to a different group. Say "not comparable", not "worse". Show the report rate in the same way: give both figures and draw no trend.
- Report clicks and reports side by side. A person who clicks and then reports has helped.
- Someone who was never assigned the course counts as not trained once the due date for everyone else, or for new staff, has passed.
- List a missing process control under Issues with a rating from the guide, and send it to `risk-register-builder` as a risk.
- If a rule appears to require training for a group, treat the condition as met and say that counsel must confirm. A general course counts as training for a risk only if its content covers that risk.
- Say so if a report leaves out a figure that points the other way, such as the report rate.
- Do not blame a person for an incident when the process allowed one message to move money or open access. Name the process control as well. Training does not replace it.
- Recommend support and extra practice for repeat clickers before discipline. Do not name people in a report to leadership.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before calculating or rating, read `references/training-guide.md` for the formulas, role topics, phishing comparison, ratings, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
