# SOC Report Guide

Use the organization's own thresholds when provided. Otherwise use these. They are defaults from this library, not professional standards.

## Which Report Answers Which Question

| Question | Report |
|---|---|
| Can we rely on the vendor's controls for our financial statements? | SOC 1 Type 2 |
| Does the vendor protect our data over time? | SOC 2 Type 2 with the Security criteria, and Confidentiality or Privacy if promised |
| Will the service stay up? | SOC 2 Type 2 with the Availability criteria |
| Were controls designed on one day? | Type 1 of either report |
| Is there something we can show the public? | SOC 3, which has an opinion but no test results |

## Where to Look

| Part | What to Take from It |
|---|---|
| Auditor's report | Opinion, period, system, carve-outs, and what the opinion depends on |
| Management's assertion | What the vendor claims, and for which system |
| System description | Products, locations, subcontractors, your expected controls, and significant changes or incidents |
| Tests and results | Each control, the test, and each deviation |
| Other information | Vendor responses and plans. The auditor does not give an opinion on this part. |

## Period

| Months Between the End of the Period and the Date You Need | Treat As |
|---|---|
| 0 to 3 | Supported, if a bridge letter reports no material change and nothing you know contradicts it |
| More than 3, up to 6 | A gap. The letter is not enough alone. Add evidence, such as your own checks, a newer report, or direct testing. |
| More than 6 | Not supported for that date |

- Measure to the date that you need. For SOX that is normally the last day of the fiscal year. For security, it is today.
- For security, a report that ended up to 12 months ago can still show how the vendor worked. Treat it as aging, as `vendor-monitoring-review` does. The need for today is then In Part.
- A period shorter than six months gives weak proof of operation.
- A move to another product, data center, or subcontractor ends the support on the day of the move, whatever the period says.
- The time between the end of the period and a move is a gap of its own. If only a weak letter covers it, write "not supported by tests" and leave it out of the supported dates.
- Give no credit for dates after a bridge letter was signed. Give little if the signer does not run or oversee the controls.

## Exceptions

1. Calculate the rate: failed / tested.
2. Decide whether you use that control. If not, say so and rate it Low.
3. Look for another control that would catch the same error and had no exceptions.
4. Check your own control over the result, with proof that it ran.
5. Read the vendor's response. Find out when the fix was made, and whether the auditor tested it.

A deviation is one failed item. A qualified opinion means that the auditor concluded that a control objective or criterion was not met in some material way. One can exist without the other.

"No occurrence in the period" means that the control was not tested. It is not a pass.

## Issue Ratings

| Rating | Meaning |
|---|---|
| Critical | Facts show that your data was exposed or that your financial records are wrong because of the gap |
| High | The main need has no support, or a relevant control failed or was never tested and nothing else covers it |
| Medium | A gap on a relevant control with another control in place, or missing proof for a control that you must run when another check would catch the error |
| Low | A gap that does not touch your use, or paperwork |

Cases that need care:

- **Not tested in the period:** rate it by what the control protects. High only if the main need depends on it. If the need does not, Low.
- **Another control might cover the gap, but nobody has shown that it would catch the same error:** keep High, and say what proof would lower it to Medium.
- **An exception on a control that acts before another tested control**, such as an unapproved change when calculation tests had no failures: Medium, if the later control would show the error.
- **Missing proof for a control that you must run, with no other check shown:** High if it is the main control over the gap. Otherwise Medium.
- **Carved-out subcontractor with no evidence:** High if it does a step that the main need depends on, such as filing taxes. Otherwise Medium.

## Subcontractors

- **Inclusive:** the report covers the subcontractor's controls.
- **Carve-out:** it does not. The report lists the controls that the vendor expects there. Get the subcontractor's own report, or proof that the vendor reviews it.

Follow only those that matter to your use. A hosting provider matters to almost every use.

## Signs That a Report Needs a Second Look

- The same wording appears for every control, or the tests describe only "inspected policy".
- The system description does not match the product.
- The auditor cannot be found in a state CPA license search, or has no record of peer review.
- The report was finished very soon after the period ended, or the vendor will not send the full report.

These are reasons to ask, not proof. Do not accuse a vendor or an auditor.

## Standards

Checked in December 2026. SOC 1, SOC 2, and AICPA references come from published guides, not the licensed text.

| Source | What It Says |
|---|---|
| AICPA SOC 1 (AT-C section 320) | Controls at a service organization that are relevant to users' financial reporting |
| AICPA SOC 2 | Trust Services Criteria of 2017, with points of focus revised in 2022. Security is always included. The others are optional. |
| Proposed new criteria | In October 2026 the AICPA proposed changes, with comments due January 15, 2027. If approved, they apply to engagements that begin on or after December 31, 2027. Not final. |
| PCAOB AS 2601 | A report on design alone is not meant to reduce the assessment of control risk. A report on operation should ordinarily cover at least six months. The auditor of the user also asks about the service auditor's reputation. |
| AICPA AU-C section 402 | The similar standard for audits of private companies |
| NIST SP 800-53 Rev. 5 | SA-9 external services, SR-6 supplier assessments |
| NIST CSF 2.0 | GV.SC-07 supplier risks assessed and monitored |
| ISO/IEC 27001:2022 Annex A | A.5.22 monitoring and review of supplier services |
| SOC 2, your own report | CC9.2 vendor risk. Your auditor may ask how you review vendor reports. |
