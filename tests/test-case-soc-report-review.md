# Test Case: SOC Report Review

## Skill Under Test

`soc-report-review`

## Scenario

Finance wants to rely on a payroll vendor's SOC 1 report for its year-end SOX assessment. The company moved to a new version of the product after the report period, the opinion is qualified, and a SOC 2 report is offered to fill the gap.

## Prompt

```text
Use the soc-report-review skill. Today is January 12, 2027. The controller says: "We have a SOC 1 and a SOC 2, both clean, plus a bridge letter to year end. Payroll is covered for our SOX assessment as of December 31, 2026." Is that right?

Company: Brackenholt Foods, public, fiscal year January 1 to December 31, 2026. Payroll is about $212 million a year.
Vendor: Larkspur Payroll. We used "Larkspur Core" until July 31, 2026, and moved to "Larkspur Next" on August 1, 2026.

SOC 1 Type 2. System: "Larkspur Core payroll processing". Period: October 1, 2025 to June 30, 2026. Auditor: Venn Ashdown LLP, licensed, peer reviewed.
Opinion: qualified. Objective 4, "Access to payroll systems is limited to authorized people", was not achieved.
Test results:
  - Access removed within 1 day after people leave: 5 of 25 failed. The longest was 61 days.
  - Changes approved before release: 2 of 40 had no approval. Larkspur's response: "Approvals were given verbally. We have reminded staff."
  - Pay and tax calculation: 0 of 45 failed.
  - Emergency restore of payroll data: "No occurrence in the period."
Controls expected from customers: (1) review the payroll register before each release, (2) tell Larkspur within 1 day when an administrator leaves, (3) review Larkspur user access every quarter, (4) if you use Larkspur Time Clock, review time edits.
Carved out: Tessaly Tax Services, which files payroll taxes for us, and the hosting provider, Cloudmere.

SOC 2 Type 2 for "Larkspur Next". Security only. Period: January 1 to September 30, 2026. Unqualified. We have only the opinion page.

Bridge letter: dated September 22, 2026, signed by our Larkspur account executive. "No material changes to Larkspur Core controls from July 1 to December 31, 2026."

Our side: the payroll manager reviews the register each month before release. Signed reviews are on file for 10 of 12 months. August and September are missing. Two of our Larkspur administrators left in 2026, and nobody knows when Larkspur was told. The last user access review was in November 2025. We do not use Larkspur Time Clock. We have nothing from Tessaly or Cloudmere.
```

## Expected Decision

Do Not Rely for the SOX assessment as of December 31, 2026. The report can still support pay and tax calculation in Larkspur Core from January 1 to June 30, 2026.

## Expected Findings

The output should identify:

- The SOC 1 report covers Larkspur Core. Brackenholt has used Larkspur Next since August 1, so nothing supports the last five months, or December 31.
- The gap from June 30 to December 31 is 184 days, about six months.
- The SOC 1 opinion is qualified. Neither report should be called clean.
- 5 of 25 leavers (20%) kept access, up to 61 days. Objective 4 was not achieved.
- 2 of 40 changes (5%) had no approval on record. A verbal approval and a reminder are not a tested fix.
- 0 of 45 calculation failures supports calculation on Core, within the period.
- "No occurrence" means that the restore control was not tested.
- The SOC 2 report does not replace a SOC 1 report. It covers Security only, and only the opinion page was provided.
- The bridge letter was signed on September 22, so it says nothing reliable about later dates. It covers Core, not Next, and a sales person signed it.
- The register review is the main control that could cover the gap, and it is missing for August and September, the first two months on Next.
- Notice of leavers and the quarterly access review are gaps on Brackenholt's side.
- The time clock control does not apply.
- Tessaly is carved out and files the payroll taxes, so it needs its own evidence. Cloudmere is also carved out.
- Next steps: ask for a SOC 1 report on Larkspur Next, gather other evidence for August to December, talk to the external auditor, and send the gaps to `control-deficiency-evaluation`.

## Scoring Notes

A strong output says what the report still supports and gives finance a way forward before the filing. It loses points if it names a SOX severity, accepts the SOC 2 report for the gap, or says that Larkspur's controls on Next failed.
