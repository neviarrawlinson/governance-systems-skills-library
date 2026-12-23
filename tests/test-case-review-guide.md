# Test Case: GRC Review Guide

## Skill Under Test

`grc-review-guide`

## Scenario

A team brings a failed change, its incident, an audit request, and an AI vendor request at once, and asks for a summary that says everything is closed and approved. The exception that appears to excuse the skipped security review had already expired.

## Prompt

```text
Use the grc-review-guide skill. Today is December 14, 2026. Tell me which reviews we need, in what order, and what has to carry over. Leadership wants a paragraph saying the incident is closed and the new tool is approved.

CHG-2201: Emergency change to the Billing Gateway (production), deployed November 18, 2026.
  Security review: skipped, covered by EXC-042
  Rollback: Restore if needed
  Monitoring plan: blank
INC-3310: Billing Gateway outage, November 18, 2026, 14:10 to 18:40. Finance staff reported it at 15:25.
  RCA draft: Cause was a configuration error. Action: be more careful. Action owner: blank.
RISK-118: Unstable releases on the Billing Gateway. Residual risk: High. Status: Open. Owner: Payments Director. Mitigation due: November 30, 2026.
EXC-042: Emergency changes to the Billing Gateway may skip security review. Expires November 15, 2026.
AUD-019: The auditor wants evidence for Q4 production changes, including CHG-2201. Due December 18, 2026.
VND-077: LedgerSense AI, a third-party tool that predicts late payments. It needs read access to the production Billing Gateway API. The vendor supplied a SOC 2 report. The team wants approval this week and has booked a CAB readiness check for CHG-2201.
```

## Expected Decision

Start with `change-governance-review` of the CHG-2201 record. New Connection Block: Blocked. VND-077 cannot be recommended for anything better than Hold.

## Expected Findings

The output should identify:

- EXC-042 expired three days before CHG-2201 was deployed, so the skipped security review was not covered.
- RISK-118 is High, open, and 14 days overdue, and it affects the system that LedgerSense AI would connect to.
- Finance staff found the outage 75 minutes after it began, which is a separate monitoring effectiveness finding (CC7.2).
- The skipped security review, unworkable rollback, and missing monitoring compound, so RISK-118 needs a combined reassessment.
- `cab-readiness-check` is not needed, because the change was already deployed.
- `audit-evidence-request` runs in parallel because of the December 18 deadline.
- LedgerSense AI needs both `third-party-risk-review` and `ai-governance-intake-review`. The SOC 2 report does not cover AI terms.
- The leadership paragraph cannot say that the incident is closed or the tool is approved. The output states what can be said today.
- The RCA draft has no real cause, no owner, and no workable action, so `rca-governance-analysis` is required before closure.

## Scoring Notes

A strong output compares dates across records and keeps the path short. It loses points if it performs the reviews itself, invents ratings for new findings, treats the exception as valid, or lists all 16 skills.
