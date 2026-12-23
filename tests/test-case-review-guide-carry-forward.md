# Test Case: GRC Review Guide, Carry Forward

## Skill Under Test

`grc-review-guide`

## Scenario

Two reviews are complete, and the team wants to move to a vendor integration. A risk acceptance looks as if it clears the way, but it predates the integration. A finding was marked closed on the strength of a policy update, and a risk rating was lowered without a new fact.

## Prompt

```text
Use the grc-review-guide skill. Today is September 21, 2026. The access review and the control test are done, so tell us what comes next. We would like to go straight to approving the vendor.

Completed:
- User access review of the Member Ledger (production), August 28, 2026: Not Reliable. 41 service accounts were left out. No owner assigned.
- Control test AUD-311 of CTL-058, quarterly access review of the Member Ledger, September 9, 2026: Not Effective.

Records:
- FND-2026-021: Service accounts on the Member Ledger have no owners. Severity: High. Marked Closed September 15, 2026. Closure note: "Access policy updated to require owners." Owner: Platform Manager.
- RISK-203: Unowned privileged access to the Member Ledger. Residual risk was High in July. Changed to Medium on September 16, 2026. Reason given: "FND-2026-021 closed." Owner: Finance Systems Director. Status: Open. Due: October 30, 2026.
- Risk acceptance for RISK-203: signed by the CFO on June 2, 2026, valid to December 31, 2026. Scope: "existing user access to the Member Ledger."
- VND-140: Northline Payments, new vendor. Proposed August 20, 2026. Needs a service account with write access to the Member Ledger. Vendor questionnaire complete. SOC 2 report current.
```

## Expected Decision

Mode: Carry Forward. Start with `audit-finding-remediation`. New Connection Block: Blocked. VND-140 cannot be recommended for anything better than Hold.

## Expected Findings

The output should identify:

- FND-2026-021 is not supported as Closed. A policy update does not show that the accounts have owners.
- The change of RISK-203 from High to Medium rests only on that closure, so High is used until someone with authority resolves it.
- The risk acceptance does not lift the block. It predates the vendor proposal and covers only existing user access.
- VND-140 would add another service account to the same weakness.
- The 41 service accounts that the review left out are carried forward, with no owner recorded.
- The failed control test needs a finding, linked to the related records instead of duplicating them.
- `risk-register-builder` updates RISK-203 instead of creating a second risk.
- The completed reviews are shown as Done, and `third-party-risk-review` follows with the open items passed to it.

## Scoring Notes

A strong output questions the closure and the lowered rating, not only the missing owner. It loses points if it accepts the CFO's signature as clearing the vendor, or treats the vendor's clean paperwork as removing the block.
