---
name: certification-readiness-assessment
description: Decides whether an organization is ready for an outside audit or certificate, such as SOC 2, ISO 27001, PCI DSS, HITRUST, or CMMC, by checking that the scope matches what customers need, that each control was running for the whole period, that required steps are done, and that the promised date can be met. Use when planning a first SOC 2 or ISO 27001 audit, choosing Type 1 or Type 2, setting an audit window or scope, doing a readiness or gap assessment, checking a compliance tool's readiness score, or when someone says "we are SOC 2 compliant" or promises a customer a report date.
---

# Certification and Attestation Readiness Assessment

## Purpose

Use this skill to decide whether to start an outside audit now, what would go wrong if you did, and what you can tell a customer today.

The work goes wrong in three common ways: the scope leaves out what the customer buys, a control started after the audit window did, or the date was promised before anyone counted the weeks.

This skill looks at your own organization before the auditor does. It does not replace the auditor's judgment, and it does not test controls. Use `soc-report-review` for a report that a vendor gave you, `control-framework-mapping` to match controls to requirements, `control-testing-workpaper` to test a control, `audit-evidence-request` once the auditor has sent a request list, `control-evidence-quality-check` for evidence that is ready to send, `internal-audit-planning` to plan the internal audit that ISO 27001 requires, and `security-questionnaire-response` for a customer's questionnaire.

## Modes

- **Plan:** No audit is booked. Choose the report or certificate, the scope, and the dates.
- **Readiness:** A scope or a window is set. Decide whether to go ahead.

If a window or a date is already set, use Readiness, and correct the plan where it is wrong.

## Review Criteria

### What the Reader Needs
- Who asked for it, and what are the exact words in the contract or request: which report, which type, which product, which criteria, by what date?
- Would a different report, a shorter window, or an interim letter satisfy them? Who can ask?

### Scope
- Does the scope cover the product, the locations, and the criteria that the reader asked for?
- What is left out, and would a reader be misled? Which vendors run part of the service?

### Period and Dates
- For a report over a period, on what date did each control start to run? Compare it with the first day of the window.
- How many times must each control run in the window, and how many times has it?
- Count back from the promised date: window end, fieldwork, report writing. Does it fit?

### Required Steps
- For ISO 27001: risk assessment, statement of applicability, a full internal audit by someone who did not do the work, and a management review.
- For SOC 2: a system description, a written statement by management, a risk assessment, and a review of the vendors that matter.

### Controls and Proof
- Does each control run as the policy says? A policy that nobody follows makes a gap of its own.
- Is there a full list to sample from, such as all changes, all new staff, and all leavers?
- What does a tool's score count, and what does it leave out?

### Independence
- Did the auditor, or the auditor's firm, design or run a control, or write a policy? Would it do so under the plan?
- Did the internal auditor check their own work?

## Decision Standards

- **Ready:** The scope fits the need, every control ran from the first day of the window, the required steps are done, and no gap is rated Blocker or Likely Exception.
- **Ready with Actions:** No Blocker. Each Likely Exception has an owner, a date, and a decision by management to accept that it may appear in the report.
- **Not Ready:** One or more Blockers, for the window or date that was proposed. Say which dates or type would work.
- **Cannot Determine:** The scope, the window, or the start dates of the main controls are unknown, and no fact shows Not Ready.

Give the **date answer** apart from the decision: **Can Be Met**, **Cannot Be Met**, or **Cannot Determine**. Judge the plan as proposed. If another plan could meet the date, put it under Options. A date can fail even when the controls are ready.

Rate each gap with the guide: **Blocker**, **Likely Exception**, **Fix Before Fieldwork**, or **Improve**.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. "SOC 2 certified" is False for everyone, because SOC 2 is a report and not a certificate. "SOC 2 compliant" with no report is Not Proven, and False when known gaps contradict it. "We are preparing for" is True if work has started.

## Required Output Format

### Readiness Summary

Report or Certificate:  
Mode: Plan / Readiness  
Proposed Scope and Window:  
Recommended Decision:  
Promised Date: Can Be Met / Cannot Be Met / Cannot Determine / None  
Can the Claim Be Made?: Yes / No / Not Applicable  
Primary Reason:

### What the Reader Asked For

| Need | What Was Asked | What Is Planned | Match? |
|---|---|---|---|
| Report and type |  |  |  |
| Product or service |  |  |  |
| Criteria or controls |  |  |  |
| Period |  |  |  |
| Date |  |  |  |

### Controls Against the Window

| Control | Runs How Often | Started or Last Run | Needed in the Window | What the Facts Show | Rating |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Show the number of days or items missed. For ISO 27001, use the audit date in place of the window.

### Required Steps

| Step | Done? | Fact | Rating |
|---|---|---|---|
|  |  |  |  |

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim.

### Date Check

Show the count from the last day of the window to the finished report, with each assumption labeled.

### Options

| Option | Scope and Window | Earliest Report | What It Gives the Reader | What It Costs |
|---|---|---|---|---|
|  |  |  |  |  |

Mark one as recommended. Do not offer an option that hides a gap.

### Actions

Write "-" under Rating for a step that is not a control gap, such as a call to the customer.

| Action | Closes | Rating | Owner | Due |
|---|---|---|---|---|
|  |  |  |  |  |

### Proposals to Change or Refuse

List any proposed step that would create false evidence, harm the auditor's independence, or mislead a reader, with a better choice. Write "None" if there are none.

### Statement That Can Be Made Today

Write wording that the facts support, for the customer or the website.

### Missing Information

List only what could change the decision, the date, or a rating.

### Readiness Record Note

Write a concise note that can be pasted into the project record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent dates, controls, auditor opinions, contract terms, or test results.
- A control cannot be fixed for days that have passed. Starting it today helps from today.
- Never suggest signing, dating, or creating a record for work that was not done on that date. A late review, dated on the day it was done and marked as late, is honest evidence.
- An exception is not a failed audit. Say what the reader will see, and let management choose between a delay and a report that shows it.
- Tell the customer early. A date that you move now costs less than a date that you miss.
- If the scope leaves out what a customer asked for, say so to that customer in writing. A small print line in the report is not enough.
- An auditor may point out gaps. The auditor may not run your controls or make management's decisions.
- Predict what an auditor may do. Do not promise it. Ask the auditor to confirm the window, the scope, and the version of the criteria.
- If a contract already requires the report, send the question of a breach to counsel.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before rating gaps, counting dates, or judging a claim, read `references/readiness-guide.md` for ratings, default times, required steps, and the state of each standard.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
