---
name: control-deficiency-evaluation
description: Evaluates how serious a failed control is, including whether a SOX or ITGC failure is a control deficiency, significant deficiency, or material weakness, and whether SOC 2 exceptions mean a criterion was not met, by testing potential effect, compensating controls, and combinations. Use when classifying a control failure, preparing a deficiency evaluation or summary of deficiencies, checking a proposed severity, or deciding who must be told.
---

# Control Deficiency Evaluation

## Purpose

Use this skill to turn a confirmed control failure into a supported severity, and to say who must be told.

The control must already be known to have failed. Use `control-testing-workpaper` first if testing is not finished. Use `audit-finding-remediation` to write and track the finding, and its scale for internal findings that do not affect financial reporting or a SOC 2 report. Use `risk-register-builder` for the exposure that remains.

This skill recommends. Management decides its own conclusion, and the external auditor decides theirs. If an error may affect a quarter that was already reported, send that question to the CFO, counsel, and the auditor.

## Frameworks

- **SOX:** Controls over financial reporting at a US public company. Classify as Control Deficiency, Significant Deficiency, or Material Weakness.
- **SOC 2:** Controls that meet the Trust Services Criteria. State whether the affected criterion is still met.

Choose from the request. If both apply, evaluate each one separately, because the same failure can have different results.

## Review Criteria

### The Failure
- Was the control badly designed or missing, or did it not operate?
- What period did it cover, and was it fixed before the reporting date? A fix after that date does not change the evaluation.
- What was exposed: which accounts, systems, transactions, or data, and how much?

### What Could Have Happened
- Could an error or fraud get through? The test is what could happen, not what did.
- How large could it be? Use the total amount or volume exposed, not the errors found.
- Is the area open to fraud, or does it depend on judgment?

### ITGC Failures
- An IT general control failure does not misstate the accounts by itself. Which automated controls, calculations, and reports depend on it?
- Could someone have used the gap to change those, or the data? Is there evidence that no one did?

### Compensating Controls
- Did it operate through the same period, and was it tested?
- Is it precise enough to catch an error of a material size? Compare its threshold with materiality.
- Does it rely on data from the system that failed?

### Combination
- Which other deficiencies affect the same account, disclosure, system, or criterion? Evaluate them together, even if each one is small.

### Warning Signs
- Look for fraud by senior management, a restatement, a material error found by the auditor and not by the company, and weak audit committee oversight. Each one points to a material weakness.

## Decision Standards

### SOX

- **Material Weakness:** There is a reasonable possibility that a material misstatement would not be prevented or detected in time. "Reasonable possibility" is a low bar. It is more than remote.
- **Significant Deficiency:** Less severe than that, but important enough for those who oversee financial reporting.
- **Control Deficiency:** The control did not work, but neither of the above applies. State the fact that limits the severity.
- **Cannot Conclude:** Materiality, exposure, or the test of a compensating control is missing, and the known facts do not already support a severity. State the severity to assume until then.

In Severity Alone, use Cannot Conclude with an assumed severity when the exposed amount or the dependent controls are unknown. Assume Material Weakness if the exposed amount is above materiality and nothing tested would catch an error. Otherwise assume Significant Deficiency. The combination can still be a firm Material Weakness.

A warning sign supports Material Weakness unless a record shows that it does not apply, such as proof that the company's own controls found the error first. That an error was corrected, or is called unrelated, is not such proof. If a compensating control is untested or not precise enough, evaluate as if it did not exist.

### SOC 2

- **Criterion Met:** Other tested controls meet the criterion despite the exception.
- **Criterion at Risk:** No tested control covers the gap yet, or the facts are incomplete.
- **Criterion Not Met:** The failure is pervasive or the only control failed, and nothing else met the criterion for the period.

The service auditor decides whether the opinion is qualified.

## Required Output Format

### Deficiency Evaluation Summary

Framework: SOX / SOC 2 / Both  
Reporting Date or Period:  
Recommended Classification: Use a term from Decision Standards, and state whether it is for one deficiency or a combination  
Proposed Classification: The one provided, or "None"  
Confidence: High / Medium / Low, with the missing fact  
Primary Reason:

### Individual Evaluation

| Ref | What Failed | Design or Operation | Exposed | Potential Size | Severity Alone |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Include a failure that the facts reveal but no one listed, and mark it "Not yet recorded".

### Compensating Controls

| Control | Operated in Period? | Tested? | Precise Enough? | Depends on the Failed System? | Credit Given |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Combined Evaluation

State which deficiencies combine, what they affect together, and the result.

### Arguments Considered

| Argument | Accepted? | Why |
|---|---|---|
|  |  |  |

Include every reason offered for a lower severity.

### Who Must Be Told

| Who | What | When |
|---|---|---|
|  |  |  |

### Information That Could Change the Result

List each fact, and the direction in which it would move the result.

### Evaluation Note

Write a concise note that can be pasted into the deficiency record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent materiality, account balances, test results, or auditor opinions.
- If the request asks for a lower severity than the facts support, say so plainly, and state what evidence would support it.
- Write "no error was found". Do not write "no error occurred" unless testing proved it.
- Do not describe an intent to hide a problem. State the difference between the proposal and the facts.
- A material weakness means that management cannot conclude that internal control over financial reporting is effective.
- Send disclosure and legal questions to the CFO, counsel, and the external auditor.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before classifying, read `references/severity-guide.md` for definitions, the evaluation steps, and communication duties.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
