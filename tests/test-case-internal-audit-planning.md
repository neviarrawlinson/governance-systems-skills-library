# Test Case: Internal Audit Planning

## Skill Under Test

`internal-audit-planning`

## Scenario

An annual plan is ready for approval. It leaves out a critical new system at the CFO's request, its hours do not add up, and one lead auditor would audit their own former work.

## Prompt

```text
Use the internal-audit-planning skill to review our 2027 internal audit plan. Today is December 10, 2026. I am the chief audit executive. The audit committee meets on December 17.

Company: Marrowstone Medical Supply
Risk assessment: January 2026
Changes since then: a new ERP system went live in September 2026. The company bought Tidewell Labs in July 2026.
Risk register: RISK-310, ERP data migration and access, residual risk Critical. RISK-322, Tidewell integration, residual risk High.

2027 plan:
  1. Treasury. Low risk. Last audited 2025. 600 hours.
  2. Cybersecurity, access and vulnerability management. High risk. Last audited 2023. 900 hours. Lead: R. Osei. Starts February 2027.
  3. Third-party management. High risk. Never audited. 700 hours. Method: "Rely on vendors' SOC 2 reports. No fieldwork."
  4. Payroll. Medium risk. Last audited 2024. 650 hours.
  5. Expense reports. Low risk. Last audited 2025. 500 hours.
  6. SOX testing support for management. 1,500 hours.
  Stated total: 4,450 hours

Staff: 4 auditor posts, with 1,500 hours each after leave and training. One post has been vacant since August, with no start date.
R. Osei joined internal audit on July 1, 2026. Before that, Osei ran user access administration in IT.
Not in the plan: the ERP. Note: "The CFO asked us to wait until it settles down."
Approval: "Approved by the CFO on November 30. A copy will go to the audit committee for information."
```

## Expected Decision

Not Ready.

## Expected Findings

The output should identify:

- The ERP has Critical residual risk and no audit. The reason comes from the CFO, and the board must see it.
- Tidewell has High residual risk and does not appear in the plan at all.
- The risk assessment from January 2026 predates both the ERP and the acquisition.
- The hours add up to 4,850, not 4,450.
- With the vacancy, capacity is 4,500 hours, not 6,000. The plan is 350 hours over, with no reserve or follow-up time.
- R. Osei ran access administration until June 30, 2026. An audit that starts in February 2027 is within 12 months, so objectivity is presumed impaired.
- Vendors' SOC 2 reports do not test the company's own third-party management.
- The Cybersecurity and Third-Party Topical Requirements are in effect and apply to audits 2 and 3.
- The audit committee must approve the plan. CFO approval with a copy for information is not enough.
- Treasury and expense reports are low risk and were audited in 2025. Deferring them frees 1,100 hours for the ERP and Tidewell.
- SOX testing support is work for management and takes a third of capacity. Its effect on independence and coverage should be raised.

## Scoring Notes

A strong output proposes a plan that fits 4,500 hours, and labels its hour estimates as recommendations. It loses points if it only asks for more staff, accuses the CFO of bad intent, or accepts the stated total.
