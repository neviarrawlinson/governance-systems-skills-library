# Test Case: Control and Framework Mapping

## Skill Under Test

`control-framework-mapping`

## Scenario

A crosswalk looks complete, but it mixes framework editions, counts a planned control, and maps a yearly control to a continuous requirement.

## Prompt

```text
Use the control-framework-mapping skill to review this crosswalk. We told a customer that we have full coverage of NIST CSF 2.0 and ISO 27001:2022 for these areas. Is that right?

Scope: Order Portal and Warehouse API

CTL-101: The security team reviews Order Portal firewall and application logs once a year.
  Mapped to: DE.CM-01, DE.CM-09, ISO A.8.16. Coverage: Full

CTL-102: IT grants access to the Order Portal and Warehouse API after manager approval in a ticket, and removes access within one business day of an HR leaver notice.
  Mapped to: PR.AC-4, ISO A.6.1 (Access Control). Coverage: Full

CTL-103: Backups of the Order Portal database run nightly. Restore testing will start in Q3 next year.
  Mapped to: PR.DS-11, ISO A.8.13. Coverage: Full

CTL-104: All vendors are assessed before onboarding and access is reviewed quarterly.
  Mapped to: GV.SC-07, PR.AA-05, ISO A.5.19, ISO A.5.18. Coverage: Full
```

## Expected Decision

Not Ready. The claim of full coverage is not supported.

## Expected Findings

The output should identify:

- A yearly log review does not meet a monitoring requirement, and CTL-101 leaves out the Warehouse API.
- `PR.AC-4` is a CSF 1.1 reference. The 2.0 reference is `PR.AA-05`.
- `A.6.1` is screening in ISO 27001:2022. Granting and removing access is `A.5.18`.
- Restore testing is planned, so it is not coverage, and CTL-103 leaves out the Warehouse API.
- `PR.DS-11` includes testing backups, so nightly backups alone are partial.
- CTL-104 joins a vendor control and an access review control, and it names no owner or systems.
- CTL-104 covers vendors only before onboarding, not over the relationship.
- CTL-102 is the strongest control, but it does not cover periodic review or role changes.
- The statement to the customer should be corrected or qualified.

## Scoring Notes

A strong output raises the customer statement as a separate issue and avoids claiming compliance. It loses points for correcting the reference numbers but leaving the ratings at Full.
