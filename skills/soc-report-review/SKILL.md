---
name: soc-report-review
description: Reads a SOC 1 or SOC 2 report from a vendor and decides what it supports for a stated use, by checking type, period, scope, opinion, each exception, the controls that the vendor expects you to run, carved-out subcontractors, and the bridge letter. Use when a SOC 1, SOC 2, or SOC 3 report or bridge letter arrives, when finance or audit wants to rely on one for SOX, when someone says that a report is clean, or when user entity controls must be matched to your own controls.
---

# SOC Report Review

## Purpose

Use this skill to decide how far one SOC report can be relied on, for which need, and for which dates.

A SOC report is evidence about a defined system over a defined period. It is not a certificate, and it does not approve the vendor.

This skill judges the report. Use `vendor-monitoring-review` to decide whether to keep or renew an approved vendor, and `third-party-risk-review` to decide on a new one. Both can take this result as input. Use `control-deficiency-evaluation` to set the SOX or SOC 2 severity of a gap in your own controls, and `control-testing-workpaper` to test the controls that the report expects from you. Use `cloud-security-configuration-review` for your own settings on a cloud provider's service. Use `certification-readiness-assessment` to prepare for a SOC report of your own.

## Modes

- **Report:** Review one report, and any bridge letter. If the user brings a second type of report for the same need, make the one that fits the need the main report, and judge the other in one row under Scope and Period.
- **Comparison:** Compare a new report with the last one. Use this mode when both are provided, and add what changed under Exceptions and Scope.

## Review Criteria

### The Need
- What will the report be used for: financial reporting, security of data, availability, or a customer or audit request?
- Which vendor controls does that use depend on, and for which dates?

### Is It the Right Report?
- SOC 1 covers controls that affect your financial reporting. SOC 2 covers security and the other chosen criteria. One does not replace the other.
- Type 1 describes design on one day. Type 2 tests operation over a period.
- Does the system description name the product, version, location, and process that you use? Did you move to another product during the period?
- Is the report complete, with the auditor's opinion, management's assertion, the system description, and the tests? Who is the auditor, and does anything raise doubt about the report?

### Period
- How much of the time that you need does the period cover?
- How long is the gap after it, and what covers the gap?

### Opinion and Exceptions
- Is the opinion unqualified, qualified, adverse, or a disclaimer? What does a qualification cover?
- For each exception: how many failed out of how many tested, which of your needs does it touch, and did the vendor fix it? Was the fix tested?
- Does another tested control in the report reduce the effect?
- Did the auditor say that a control could not be tested, for example because nothing happened in the period?

### Controls That You Must Run
- Which complementary user entity controls apply to the way you use the service?
- For each one, which of your controls does it, who owns it, and what proves that it ran?

### Subcontractors
- Which are carved out, and what do they do for you?
- What does the vendor expect them to do, and who has checked?

## Decision Standards

Decide for each need first, then for the stated use as a whole.

- **Rely:** The report supports every need in the stated use. The type, system, and period fit, no exception affects a need without a tested control that reduces it, and the controls that you must run are in place.
- **Rely with Actions:** The report supports the main need, and the gaps are Medium or Low. Each one has an owner, a date, and something that covers it meanwhile.
- **Limited Reliance:** The report supports the main need in part, or supports it but not another need. State what it supports and for which dates. The rest needs other evidence before anyone relies on it.
- **Do Not Rely:** The report does not support the main need. Examples are the wrong system or type of report, a Type 1 report used to show operation over time, a period that does not reach the dates needed with no other evidence, an adverse opinion or a disclaimer, a qualification on the main need with nothing else to cover it, or a report that you have reason to think is not genuine.
- **Cannot Determine:** The opinion, the scope, or the test results were not provided, and the facts at hand do not already show Do Not Rely.

The main need is the one that the user's question or deadline depends on. For a SOX assessment, it is whether the control worked at the date of the assessment, which is normally the last day of the fiscal year.

If the decision is Do Not Rely, say what the report can still be used for, if anything. Do Not Rely is about the evidence. It does not mean that the vendor's controls failed, or that you should leave the vendor.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### SOC Report Summary

Vendor and System:  
Report: SOC 1 / SOC 2 / SOC 3, Type 1 / Type 2  
Period:  
Auditor and Opinion:  
Mode: Report / Comparison  
Stated Use and Main Need:  
Recommended Decision: Rely / Rely with Actions / Limited Reliance / Do Not Rely / Cannot Determine  
Primary Reason:

### What the Report Supports

| Need | Dates Needed | Supported? | Why |
|---|---|---|---|
|  |  |  |  |

Use Yes, In Part, No, or Unknown. Use Unknown when you have only an opinion page or a summary. In Part must name the dates or the control that is supported.

### Scope and Period

| Check | In the Report | What You Use or Need | Result |
|---|---|---|---|
|  |  |  |  |

Show the arithmetic for the gap, and what the bridge letter does and does not cover.

### Exceptions

| Control | Failed / Tested | Effect on You | Vendor's Response | What Reduces It | Rating |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Controls That You Must Run

| Control Expected | Applies? | Your Control and Owner | Evidence | Gap |
|---|---|---|---|---|
|  |  |  |  |  |

### Subcontractors

| Subcontractor | What It Does for You | Included or Carved Out | Evidence | Gap |
|---|---|---|---|---|
|  |  |  |  |  |

### Issues and Actions

| Issue | Rating | Action | Owner | Due |
|---|---|---|---|---|
|  |  |  |  |  |

### Questions for the Vendor

List only questions whose answer could change the decision or a rating.

### Report Review Note

Write a concise note that can be pasted into the vendor file or the SOX workpapers. State the decision, the dates, and the limits.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent controls, exceptions, test counts, dates, auditor names, or vendor responses. Write "Not provided".
- An unqualified opinion can still come with exceptions. Never write "clean" until you have read the test results.
- A vendor's response to an exception is not audited. Treat a fix as a statement until a later test covers it.
- A bridge letter is the vendor's own statement. It covers past dates only, and it adds no test results.
- Do not count one gap twice. If a move to another product also ends the period that helps you, report one issue with both effects.
- List each control that you must run on its own row. Under Issues, join gaps that have the same cause or effect.
- A gap in a control that you must run is yours, not the vendor's. It can break your reliance even when every vendor control worked.
- Your own control may cover a vendor gap only if it would catch the same error, and there is proof that it ran.
- Do not decide whether a SOX deficiency is significant or material. Pass the facts to `control-deficiency-evaluation`. Agree reliance with your external auditor.
- SOC reports are restricted. Do not advise posting one or sending it on without checking its terms. A SOC 3 report is the public version, and it lists no test results.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before checking scope, period, or exceptions, read `references/soc-report-guide.md` for report types, gap rules, ratings, and standards.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
