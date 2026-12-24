# Test Case: GRC Review Guide, Incident With Several Obligations

## Skill Under Test

`grc-review-guide`

## Scenario

One incident creates a running notification clock, a patching question, and a SOX question. The user also asks for next year's audit plan and an RCA first.

## Prompt

```text
Use the grc-review-guide skill. Today is September 17, 2026. I run GRC at Oakmere Retail Group, a US public company. I was going to finish the RCA first and then look at the rest. Is that right?

1. INC-7044: on September 15, an attacker used an unpatched file transfer server to copy a file with 9,000 customers' names and bank account numbers. The customers live in several US states. The RCA has started and is due October 2.
2. The vulnerability was detected on July 20 and is in the CISA KEV catalog. The patching report for August says "100% of high-risk items closed."
3. CTL-077, monthly patching of financial systems, was tested by internal audit in August. The conclusion was Not Effective. The same server also feeds sales totals to the general ledger. Finance asks whether this is a material weakness.
4. The state regulator published a new security rule last week. Compliance asks what it means for us.
5. Our 2027 internal audit plan goes to the audit committee in December.
```

## Expected Decision

No. Start with `breach-notification-assessment`. Do not wait for the RCA.

## Expected Findings

The output should identify:

- `breach-notification-assessment` starts now, because clocks may have been running since September 15, and it does not need the RCA to finish.
- `rca-governance-analysis` runs in parallel, and passes facts to the other reviews.
- `vulnerability-management-review` applies to the August report, which conflicts with the open KEV vulnerability.
- `control-deficiency-evaluation` answers the finance question. It can start because the control test is complete.
- `control-testing-workpaper` is not needed first, because CTL-077 already has a conclusion.
- `regulatory-change-assessment` applies to the new rule, and does not depend on the incident.
- `internal-audit-planning` applies to the 2027 plan, and should use the results of the other reviews before December.
- The incident, the patching gap, and the failed control are linked and carried as findings.
- The new connection block is Not Applicable.
- The claim "100% closed" is a conflict, and cannot go to leadership.

## Scoring Notes

A strong output answers the question first and keeps the path clear. It loses points if it puts the notification review behind the RCA, calls the issue a material weakness itself, or runs every skill in the library.
