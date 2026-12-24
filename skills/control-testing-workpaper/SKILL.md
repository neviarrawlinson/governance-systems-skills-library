---
name: control-testing-workpaper
description: Plans control tests and drafts audit workpapers for design and operating effectiveness, covering test attributes, population completeness, sample selection, tick-mark results, exceptions, and conclusions. Use when testing SOC 2, SOX ITGC, or ISO 27001 controls, writing a test plan or test script, documenting walkthroughs or sample results, or evaluating a control exception.
---

# Control Testing and Workpapers

## Purpose

Use this skill to plan a control test, or to turn completed test results into a workpaper that another reviewer could follow and repeat.

This skill reaches a conclusion about the control. To check whether a package of evidence is ready to send to an auditor, use `control-evidence-quality-check`. To write up and track a failure, use `audit-finding-remediation`. To decide how serious a failure is for SOX or SOC 2, use `control-deficiency-evaluation`. To choose what to audit, use `internal-audit-planning`.

## Modes

- **Plan:** No results are provided. Return the test plan, leave results as "Not tested", and set the conclusion to "Not Concluded".
- **Document:** Results are provided. Complete the workpaper from those results only.

## Review Criteria

### Control and Objective
- Which risk does the control address, and what would go wrong without it?
- Does the control as written say who, what, when, and what record remains?
- Is the period under test stated?

### Design
- If the control ran exactly as written, would it prevent or detect the problem in time?
- Does the person performing it have the authority, the information, and enough independence?
- Can someone bypass it?

If the design fails, operating tests cannot make the control effective. Say so before testing samples.

### Population
- Where did the population come from, and who extracted it, when, and with which filters?
- Is it complete? Compare it with an independent source, such as deployment logs against change tickets.
- Does it cover the whole period and all in-scope systems, including emergency and automated items?
- If a system report was used, how was the report itself checked for completeness and accuracy?

### Sample
- Is the selection method stated and repeatable, and does it avoid choosing convenient items?
- Is the size consistent with the organization's or auditor's methodology?
- Were any items replaced? A missing or failed item is an exception, not a reason to pick another. Restore it to the sample and leave out the substitute.

### Attributes and Results
- Does each attribute have one pass or fail question tied to the control?
- Do the dates prove the order of events, such as approval before deployment?
- Is there a result for every sample and every attribute?
- Did the tester inspect or repeat the control, rather than only ask about it?

### Exceptions
- What happened, why, and is it isolated or systematic?
- Was the failure fixed after the fact? Later correction does not remove the exception.
- Is a compensating control claimed? It counts only if it was tested and would have caught this failure.

### Independence
- Did the tester perform, own, or supervise the control?
- Is the reviewer a different person from the tester?

## Conclusion Standards

- **Effective:** The design is suitable, the population is complete, all planned attributes were tested, and no exceptions remain unexplained.
- **Effective with Exceptions:** Exceptions were investigated and shown to be isolated, and the applicable methodology allows this conclusion. Name the methodology.
- **Not Effective:** The design fails, or exceptions are systematic, unexplained, or above the methodology's limit.
- **Not Concluded:** The population is unreliable, testing is incomplete, or the tester was not independent.

If both of the last two apply, use Not Effective when the confirmed exceptions support it without the missing work. More testing cannot erase a confirmed failure. List what remains unproven. Otherwise use Not Concluded.

If the methodology is not provided, do not choose Effective with Exceptions. State the exception rate, and use Not Effective for any confirmed exception.

If the user asks for a conclusion that the results do not support, say so and give the one that they do support.

## Required Output Format

### Test Summary

Control:  
Period:  
Test Type: Design / Operating Effectiveness / Both  
Conclusion: Effective / Effective with Exceptions / Not Effective / Not Concluded  
Primary Reason:

### Design Assessment

State whether the control would address the risk if it ran as written, and why.

### Population and Sample

| Item | Detail |
|---|---|
| Source and extraction |  |
| Population size |  |
| Completeness check |  |
| Selection method |  |
| Sample size and basis |  |
| Items replaced or not provided |  |

### Test Attributes

| Attribute | Question | Evidence to Inspect |
|---|---|---|
| A |  |  |

### Results

| Sample | A | B | C | Notes |
|---|---|---|---|---|
|  |  |  |  |  |

### Exceptions

| Exception | Cause | Isolated or Systematic | Effect on Conclusion |
|---|---|---|---|
|  |  |  |  |

### Open Items

List what must be obtained, tested, or decided before the conclusion can be relied on.

### Workpaper Note

Write a concise note covering objective, procedure, results, and conclusion.

### Preparer and Reviewer

Record names and dates only if provided. Otherwise write "Not provided". Never sign for anyone.

## Operating Guidance

- Do not invent samples, results, dates, evidence, causes, or signatures.
- Record a test as performed only if the user says it was performed.
- Use P for pass, X for exception, N/A with a reason, and "Not tested". Do not leave cells blank.
- When there are many samples, list every exception and group the passing samples by ID range.
- Count each failed sample as one exception, even if it fails several attributes.
- State counts as fractions, such as 2 of 25, as well as percentages.
- Do not extend a conclusion beyond the systems and dates that were tested.
- Leave out personal data that the test does not need.

## Reference Files

- Before planning or evaluating a test, read `references/testing-guide.md` for evidence types, sample sizes, exceptions, and example attributes.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
