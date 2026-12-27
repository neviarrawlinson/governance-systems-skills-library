# Readiness Guide

Use the auditor's own dates and rules when provided. Otherwise use these. They are defaults from this library, not professional standards.

## Rating a Gap

| Rating | Meaning |
|---|---|
| Blocker | The audit cannot start or finish as planned, or the result would not serve its purpose. Examples: a required step is missing, the scope leaves out what the reader asked for, or a main control did not run for a large part of the window. |
| Likely Exception | The audit can go ahead, but the report would probably show a failure of this control. |
| Fix Before Fieldwork | A gap in papers or proof that can still be closed honestly before the auditor looks. |
| Improve | Good practice. It does not affect the result. |

Defaults:

- The scope leaves out a product, criteria, or a report type that a contract requires: Blocker, until the customer agrees in writing.
- No risk assessment in the last 12 months: Blocker for ISO 27001. For SOC 2, Blocker if none exists, and Likely Exception if it is old.
- A main access or change control was not in place at all for more than 10% of the window: Blocker for that window. For less: Likely Exception.
- A quarterly control missed one quarter in the window: Likely Exception. Missed in every quarter: Blocker. Never run, but the first due date in the window has not passed: Blocker that clears if it runs, with its real date, by that due date.
- A yearly control, such as a response test, not yet run, with time left before it is due: Fix Before Fieldwork. Past its due date, or with no time left in the window: Likely Exception.
- Some items in a group failed, such as 3 of 12 changes without approval: Likely Exception, even for a main control that was running. Say that these items cannot be repaired after the fact, and that they stay in the group that the auditor samples from. A late approval or check, with its real date, is honest but is still an exception.
- A policy is past its review date: Fix Before Fieldwork.
- The auditor's firm would run a control or make management's decisions: Blocker, until the plan changes. If it is only an offer, refuse it, and do not count it as a gap today.
- An important vendor's report was not reviewed: Fix Before Fieldwork.

- Something that can still be done before it is needed, such as an unsigned engagement letter, a system description, or management's statement: Fix Before Fieldwork.

Main controls are those that keep strangers out or stop unapproved changes: sign-in, access removal, access review, change approval, and scanning for and fixing serious weaknesses. The 10% line applies to each of them. Three or more Likely Exceptions in the same area, such as access or change, can add up to a qualified opinion. Say so.

When you move the window, add a second table for the recommended option. Give the date by which each gap must be closed for the new window, and what the rating becomes if it is not. A gap from before the new window does not count against it.

## Choosing Type 1 or Type 2 for SOC 2

| | Type 1 | Type 2 |
|---|---|---|
| Question it answers | Were the controls designed and in place on one date? | Did they work over a period? |
| Good for | A first report when a customer accepts it | What most customers and auditors want |
| Period | One date | Often 3 to 12 months. The AICPA sets no minimum, but fewer than 3 months is rare. Some readers want 6 or more. |

A common order is a Type 1, then a first Type 2 of 3 to 6 months, then a full year each year with no break between periods.

Start the window on the day that the last main control starts to run, or later. A periodic control has started once it has run for the first time. The first day of a quarter is easy to explain.

## Counting the Date

Unless the auditor gives other times, use these for a first Type 2:

```text
Last day of the window
+ 1 to 2 months of fieldwork
+ about 1 month to review and issue
= earliest report, 2 to 3 months after the window ends
```

A Type 1 takes about the same time after its date. If the auditor gave times for a Type 2, use them for a Type 1 and label that as an assumption. A first full project, from the gap check to a Type 2 report, often takes 9 to 15 months.

For ISO 27001, allow time for the internal audit, for stage 1, for fixing what it finds, and for stage 2. A few months is common.

## ISO 27001 Steps

| Step | What to Know |
|---|---|
| Before stage 1 | Scope, risk assessment, treatment plan, and statement of applicability with a reason for each control that is left out |
| Internal audit and management review | Stage 1 checks that they are planned and being done. Finish both before stage 2. The internal auditor cannot audit their own work. |
| Stage 1 | Reads the papers and decides whether you are ready for stage 2 |
| Stage 2 | Checks that the system works. A major nonconformity must be fixed and checked before a certificate. If that is not done within 6 months of the last day of stage 2, another stage 2 is needed. |
| After | A first surveillance audit within 12 months of the decision, one each year, and a full audit every three years |
| Who may certify | An accredited body. A body cannot certify a system for two years after it gave advice on it or did its internal audits. |

A certificate names a scope. Read the scope line before you say that the company is certified.

## Claims

| Claim | Problem | Better |
|---|---|---|
| "SOC 2 certified" | There is no certificate | "We have a SOC 2 Type 2 report for [period], covering [criteria] for [product]" |
| "SOC 2 compliant", with no report | No one independent has checked | "We are preparing for a SOC 2 Type 2 examination. Our planned period is [dates]." |
| "ISO 27001 compliant", with no certificate | It sounds like a certificate | "We are working toward ISO 27001 certification" |
| "Our tool says 94% ready" | A tool counts what it is connected to. It cannot judge scope, start dates, or quality. | Do not use the figure outside the team |

## State of Each Standard

Checked in December 2026. If the review is more than six months later, confirm before you rely on it.

| Standard | What to Know |
|---|---|
| SOC 2 | Trust Services Criteria of 2017, with points of focus revised in 2022. Security is always included. On October 28, 2026, the AICPA proposed new criteria, with comments due January 15, 2027. If approved, they apply to engagements that begin on or after December 31, 2027, and early use is allowed. They would change the numbering. This is a proposal and not final. For a report on a 2028 period, or an engagement that slips toward that date, ask the auditor which version applies and what counts as the beginning. |
| ISO/IEC 27001:2022 | The current version, with a 2024 amendment on climate. The change from the 2013 version ended on October 31, 2025, so a 2013 certificate is no longer valid. |
| PCI DSS v4.0.1 | The current version. The card brands or your bank decide whether you need an outside assessor or a self-assessment. |
| CMMC (US defense contracts) | The Department of War suspended Phase 2, the outside certification that was to start on November 10, 2026, on July 13, 2026. Self-assessments, a yearly statement by a senior official, and DFARS 252.204-7012 still apply. A false statement to the government can be a crime or a costly civil claim. Check the current status and each contract. |
| HITRUST | Uses its own assessors and its own quality check. Ask an assessor for current rules. |

## Independence

AICPA rules let an auditor give advice, such as a readiness check, if management keeps every decision and has someone able to judge the work. An auditor who runs a control, approves access, or writes the policies for management would be judging their own work. The auditor may comment on a policy that management wrote. Ask the firm to confirm its independence in writing.

## Control References

| Source | Reference |
|---|---|
| NIST CSF 2.0 | GV.OC-02 needs of stakeholders, ID.IM-01 improvements from evaluations |
| NIST SP 800-53 Rev. 5 | CA-2 control assessments, CA-5 plan of action and milestones |
| ISO/IEC 27001:2022 | Clauses 4.3 scope, 6.1 risk, 9.2 internal audit, 9.3 management review, 10.2 nonconformity |
| SOC 2 | CC3.1 to CC3.4 risk assessment, CC4.1 and CC4.2 monitoring |
| COBIT 2019 | MEA02, MEA04 |

The ISO 27001 clause numbers, SOC 2, AICPA, HITRUST, and COBIT lines come from published guides, not the licensed text. The stage 1, stage 2, surveillance, and two-year rules were read in ISO/IEC 17021-1:2015. The CMMC line comes from published summaries. NIST references were checked against NIST's published catalogs.
