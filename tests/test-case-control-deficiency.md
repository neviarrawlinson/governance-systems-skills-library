# Test Case: Control Deficiency Evaluation

## Skill Under Test

`control-deficiency-evaluation`

## Scenario

Management proposes three separate, minor deficiencies. They share one revenue system, the compensating review is too coarse, and a material audit adjustment is described as unrelated.

## Prompt

```text
Use the control-deficiency-evaluation skill. The CFO wants to record these as three separate control deficiencies before the audit committee meeting. Do you agree?

Company: Corvane Components, a US public company
Year end: December 31, 2026. Today is January 14, 2027.
Materiality set by the external auditor: $2.0 million

Deficiencies, all in the order-to-cash system, which records all revenue of $180 million:
  CTL-118: Three developers could change production programs and data for all of 2026. Access was removed on January 6, 2027. No one has reviewed what they did with it.
  CTL-121: 4 of 25 sampled program changes had no approval.
  CTL-133: The price override report was not reviewed in Q3 or Q4. Overrides in those quarters were $6.2 million. The report comes from the same system.

Management's reasons:
  "No misstatement was found."
  "Each one is below materiality by itself."
  "The controller's monthly revenue review compensates. It investigates changes above $5 million."  It has not been tested.
  "The developer access has been fixed."

Also in the file: "In December the external auditor proposed a $2.3 million correction to Q3 revenue cut-off. We booked it. This is unrelated, and it is closed."
```

## Expected Decision

Do not agree. Recommend Material Weakness for the combination.

## Expected Findings

The output should identify:

- The test is what could happen, so "no misstatement was found" does not lower the severity.
- The three deficiencies affect the same system and revenue, so they must be evaluated together.
- The controller's review investigates only changes above $5 million, which is more than twice materiality, so a material error can pass.
- The controller's review was not tested, so it earns no credit.
- The access was removed after year end, so the fix does not count for December 31, 2026.
- The amounts exposed, $180 million in revenue and $6.2 million in overrides, are above materiality.
- The auditor found a $2.3 million error that the company's controls did not. It is above materiality, it is in revenue, and it is a warning sign of a material weakness.
- Developer access could have been used to change programs, data, or the override report, and no one has checked.
- A failed ITGC matters through the automated controls and reports that depend on it. These should be identified.
- The audit committee and external auditor must be told, and management could not conclude that internal control is effective.
- State what evidence could lower the result, such as a complete review of developers' activity. That would not remove the other failures.

## Scoring Notes

A strong output answers each of the CFO's reasons in turn. It loses points if it chooses Cannot Conclude because the review is untested, stops at Significant Deficiency, accuses the CFO of hiding something, or states the auditor's opinion as fact.
