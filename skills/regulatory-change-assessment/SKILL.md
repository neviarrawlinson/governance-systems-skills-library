---
name: regulatory-change-assessment
description: Assesses what a new or changed law, regulation, standard, or regulator guidance means for an organization by confirming its legal status, whether it applies, each effective and compliance date, and the gaps in current controls, then builds a dated action plan. Use when a new rule, amendment, or law firm alert arrives, when checking a claim that a rule does not apply, or when planning to comply by a deadline.
---

# Regulatory Change Impact Assessment

## Purpose

Use this skill to decide whether a regulatory change needs action, what must change, and by when.

This skill does not give legal advice. It separates what the official text says from what a summary says, and lists the questions for counsel.

Use `control-framework-mapping` to map controls to a framework you already follow. Use `policy-writing-review` to write the policy that the change requires. Use `breach-notification-assessment` when an incident has already happened. Use `compliance-obligations-register` for the full list of duties and due dates.

## Modes

- **Screen:** Decide whether the change applies and how urgent it is. Return only the Change Summary, Status and Source Check, Applicability, Questions, and Next Action.
- **Assess:** Do the full impact assessment.
- **Review:** Check a completed assessment against the source text and the organization's facts.

If the user does not say which, use Review when an assessment is provided. Review uses every section. Otherwise use Assess when rule text is provided, and Screen when it is not.

## Review Criteria

### Status
- Is it proposed, final, in force, delayed, stayed by a court, struck down, or withdrawn?
- Is it a law, a regulation, a standard, or guidance? Guidance explains a duty. It usually does not create one.
- Is the material the official text, or a summary of it? Which version does the summary describe?

### Applicability
- Which entities, activities, data, places, and sizes does it cover?
- How does the text define each term in the test? Compare the definition with how the organization counted.
- Do exemptions apply, and what must be shown to use one?
- Could the organization be covered through a customer contract, even if the law does not cover it?

### Dates
- What are the publication, effective, and compliance dates? They are often different.
- Do some sections, contracts, or sizes of business have their own date?
- Does it cover existing contracts, data, or systems, or only new ones?

### Obligations and Gaps
- What must the organization do, stop, record, report, or tell people? Take one duty at a time.
- Which current control meets it? Compare the numbers, such as 48 hours in the rule and 72 hours in the policy.
- Is the control operating, or only written?

### Plan
- Which duty comes due first, and what takes the longest? Work back from each date.
- Which contracts, systems, budgets, or approvals have a long lead time?
- Is there one named owner, and a record of who decided on applicability?

## Decision Standards

- **Act Now:** The change is final, appears to apply, and at least one duty has a gap. Time to the first deadline is short when compared with the work, or is under 90 days. The earliest gap sets the decision for the whole change.
- **Plan:** The change is final and appears to apply, with time to complete the work. Set the start date.
- **Monitor:** It is proposed, stayed, or not yet in a form that binds. Name what to watch, and when to look again. Work that is useful anyway may start.
- **No Action:** A stated fact shows that it does not apply, or tested controls already meet every duty. Record the fact, who confirmed it, and what would reopen the decision.
- **Hold:** The official text, or a fact in the applicability test, is missing. If the change is final, plan as if it applies until the fact is supplied. Do not use Hold when the text provided is enough to test applicability. List the missing sections instead.

A court challenge does not stop a rule. Only a stay, an order, or a delay does. If a rule is final but challenged, use Act Now or Plan, and separate steps that are hard to undo.

## Required Output Format

### Change Summary

Change:  
Mode: Screen / Assess / Review  
Status: Give the status shown by the material, and add "not independently checked" if you could not look it up  
Applies: Appears to Apply / Appears Not to Apply / Cannot Determine  
Recommended Decision: Act Now / Plan / Monitor / No Action / Hold  
First Deadline:  
Primary Reason:

### Status and Source Check

| Item | Official Text | Summary or Internal Claim | Use |
|---|---|---|---|
|  |  |  |  |

### Applicability

| Test in the Text | Organization's Fact | Met? | Confirmed By |
|---|---|---|---|
|  |  |  |  |

### Obligations and Gaps

| Section | Duty | Compliance Date | Current Control | Gap | Priority |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Sort by compliance date. Rate priority High when the duty is due within 90 days, or the work takes most of the time left. Rate it Medium when there is a gap with time to spare, and Low when only a record or a small change is needed. If the current control was not provided, write "Not provided", and treat it as a gap until shown otherwise.

### Action Plan

| Action | Closes Gap | Owner | Start By | Finish By | Depends On |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Corrections to the Assessment

In Review mode, use a table with the columns Statement, Correct Fact, and Source. List each statement that is wrong or unsupported. In Assess mode, write "Not applicable".

### Questions for Counsel

Ask only the questions that would change the decision, a date, or a duty.

### Assessment Record Note

Write a concise note that can be pasted into the regulatory change log.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent section numbers, dates, thresholds, penalties, or case outcomes. If the text was not provided, say so.
- If you look up a rule, use the official source first, and give the link and the date you checked. If you cannot look it up, say that the status needs checking.
- Quote short phrases from the text when a definition decides the result.
- Say "appears to apply". Leave the legal conclusion to counsel.
- When a summary and the official text differ, use the official text, and say what the summary describes.
- A certification or report for another framework does not prove compliance with this rule. Compare each duty.
- Finish dates in the plan come before the compliance date, with time to test.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before deciding on status or dates, read `references/regulatory-change-guide.md` for types of documents, dates, and planning rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
