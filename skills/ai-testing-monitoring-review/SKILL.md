---
name: ai-testing-monitoring-review
description: Plans and checks how an AI system or model is tested before launch and watched afterward, by checking the test cases, the baseline, missed cases and false alarms, results by group, sample size, the version tested, stop points, drift, and who acts on alerts. Use when writing an AI test plan, evaluation, or monitoring plan, when judging test results, benchmark scores, or red team results, when a model or prompt changes, when AI performance seems to drop, or when someone says "it's 98% accurate", "it passed all our tests", or "we monitor it".
---

# AI Testing and Monitoring Review

## Purpose

Use this skill to decide what an AI test really proves, and whether anyone would notice if the system got worse.

A test covers one version, on some cases, on one day. After that, the model, the users, and the world change. A good test tells you when to stop, and good monitoring tells you when you have to.

This skill looks at the evidence in depth. Use `ai-risk-assessment` to decide whether the whole use is acceptable, `ai-vendor-review` for a supplier's claims and terms, `security-logging-monitoring-review` for attacks on systems in general, `control-testing-workpaper` for a test of a control by an auditor, and `ai-incident-review` when wrong outputs have already caused harm.

## Modes

- **Plan:** Write or check a plan for tests or monitoring.
- **Review:** Judge results that exist, or monitoring that runs.

If the request has both, use Review and end with the plan.

## Review Criteria

### The Question
- What must the system get right? Which error hurts most, and whom?
- Were pass marks set before the results were known?

### The Cases
- Do they look like the real ones in time, language, channel, and kind of person? Are hard and rare cases in it?
- Were any used to build, tune, or prompt the system?
- Who decided the right answer, and did two people agree?

### The Numbers
- How does it compare with the simplest rule and with what people do today?
- How many of the serious cases did it miss? How many alarms were false? Show both as counts.
- Are there enough serious cases to trust the rate? What is the range?
- What are the same figures for each group and language?

### Language Models and Agents
- Was each case run more than once, since answers vary?
- If another model graded the answers, did people check a sample of the grades?
- Were tricks, harmful requests, and wrong use of tools tried?

### The Version
- Are the model, prompt, settings, and data sources that were tested the same as those in use?
- Which changes trigger a new test, and does anyone learn of a change by the vendor?

### Watching It Live
- Does anyone measure right and wrong, or only whether it is up?
- How is the truth learned later: a sample that a person checks, complaints, outcomes?
- What is the normal level, at which point does someone act, and who has the power to stop it?
- When did an alert last lead to an action?

## Decision Standards

Give two answers. One can be good while the other is not.

**Testing:**
- **Sufficient:** The cases are like the real ones and were not used to build it, the current version was tested, the serious error was counted with enough cases, groups were checked, and it met marks that were set before.
- **Sufficient with Gaps:** Only Medium or Low gaps remain, each with an owner and a date.
- **Not Sufficient:** A High or Critical gap remains, or the system failed its marks or did no better than a simple rule.
- **Cannot Determine:** Results or test cases were not provided, and no fact shows Not Sufficient.

**Monitoring:**
- **Working:** The serious error is measured, each measure has a stop point and a person with the power to act, and alerts were acted on.
- **Working with Gaps:** Only Medium or Low gaps remain.
- **Not Working:** The serious error is not measured, nobody acts, or another High gap remains.
- **Not Started:** The system is not live. Judge the plan in the gap review.

**Use Now** is a third answer: **Go On**, **Limited Use** (name the limit), **Stop**, or **Do Not Start**. With a Critical gap, choose Limited Use only when the limit keeps the serious error from reaching a person, and people are there to do the work. Otherwise, or if you do not know that those people are there, choose Stop, name what takes over, and say what would change it to Limited Use. If a serious error is likely to have been missed in live use, looking back at past cases is an action today, and so is `ai-incident-review`.

Rate each gap Low, Medium, High, or Critical with the guide.

## Required Output Format

### AI Testing and Monitoring Summary

System and Version in Use:  
Version Tested:  
Mode: Plan / Review  
Most Harmful Error:  
Testing: Sufficient / Sufficient with Gaps / Not Sufficient / Cannot Determine  
Monitoring: Working / Working with Gaps / Not Working / Not Started  
Use Now: Go On / Limited Use / Stop / Do Not Start  
Primary Reason:

### Act Now

List steps for today, each with an owner. Write "None" if there are none.

### What the Numbers Show

| Measure | Result | How It Was Worked Out | What It Means |
|---|---|---|---|
| Accuracy |  |  |  |
| Simplest rule |  |  |  |
| Serious cases missed |  |  |  |
| Alarms that were right |  |  |  |
| Range for the miss rate |  |  |  |
| Expected misses in live use |  |  |  |

Adapt the rows when the system does not sort cases. For a system that writes text, use the share of answers with a serious error, by type. For a plan with no results, give the marks to reach.

### Results by Group

| Group | Cases | Serious Cases | Missed | Can It Be Judged? |
|---|---|---|---|---|
|  |  |  |  |  |

### Claim Check

| Claim | Result | Facts |
|---|---|---|
|  |  |  |

Use True, True in Part, False, or Not Proven. Write "Not applicable" if there is no claim.

### Gap Review

| Area | What the Facts Show | Rating | Smallest Fix |
|---|---|---|---|
| Rate of the serious error |  |  |  |
| Pass marks set first |  |  |  |
| Cases like the real ones |  |  |  |
| Cases kept apart from building |  |  |  |
| Enough serious cases |  |  |  |
| Groups and languages |  |  |  |
| Right answers agreed |  |  |  |
| Tricks and misuse |  |  |  |
| Version tested is the one in use |  |  |  |
| New test after a change |  |  |  |
| Live errors measured |  |  |  |
| Stop points and power to act |  |  |  |
| Alerts acted on |  |  |  |

Write "None" under Rating when there is no gap, and "Not provided" when there are no facts.

### Test Plan

| Test | Cases Needed | Pass Mark | Who | When |
|---|---|---|---|---|
|  |  |  |  |  |

### Monitoring Plan

| Measure | How the Truth Is Found | How Often | Act When | Who Can Stop It |
|---|---|---|---|---|
|  |  |  |  |  |

Mark each number that you propose as a recommendation.

### Actions

| Action | Gap It Closes | Owner | Due |
|---|---|---|---|
|  |  |  |  |

### Statement That Can Be Made Today

Write wording that the results support, with the version, the date, and the number of cases. Write "Not applicable" if no one needs it.

### Missing Information

List only what could change an answer.

### Test Record Note

Write a concise note that can be pasted into the model or test record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Put steps for today or before a fixed date under Act Now, and the rest under Actions. Do not repeat a step.
- A figure that is right for an old version, or that hides the serious error, is True in Part.
- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent results, cases, groups, versions, or pass marks.
- Show counts next to every percentage. "9 of 12" says more than "75%".
- Do not present a rate from a few cases as exact. Give the range, or say that there are too few.
- Do not estimate live harm without saying which figures it rests on.
- "No failures" in a small test is not zero risk. Use the rule in the guide.
- A public benchmark score is about the model, not about your use.
- Work done by a person who checks an output does not count as the system being right.
- Uptime, speed, and cost are not quality.
- Do not ask for real records of people. Ask for counts, or made-up cases.
- Do not write harmful test text. Describe the kind of test.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before rating or doing arithmetic, read `references/testing-guide.md` for formulas, sample sizes, default ratings, monitoring measures, and frameworks.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
