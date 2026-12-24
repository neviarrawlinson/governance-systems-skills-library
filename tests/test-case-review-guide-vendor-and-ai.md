# Test Case: GRC Review Guide, Vendor, AI, and Data Work

## Skill Under Test

`grc-review-guide`

## Scenario

A new program mixes a current vendor, a new AI agent, a contract, old data, and a system go-live. Several skills sit close together.

## Prompt

```text
Use the grc-review-guide skill. Today is March 9, 2027. No reviews have been done on these items this year. What do we run, and in what order? The program lead suggests "one vendor review and one risk register entry for everything."

1. Our approved payroll vendor, Orrin Pay, renews on June 1, 2027. We must give notice by April 2 to cancel. Its last review was in January 2025.
2. A new vendor, Sablefield AI, offers an agent that would approve or refuse tenants' hardship requests without staff. It would connect to our Tenant System (production). The intake form is complete. A draft contract arrived, and procurement wants to sign on March 26.
3. The Tenant System will move to a new platform on April 19. Management wants to know what could go wrong before they agree.
4. RISK-402: shared admin accounts on the Tenant System. Residual risk: High. Owner: IT Director. Status: Open. Due: February 28, 2027.
5. IT wants to erase the old tenant files from 2012 to 2018 before the move.

Organization: Marlpit Housing Trust, a housing provider in the United States.
```

## Expected Decision

Mode: Route. New Connection Block: Blocked for Sablefield AI. One vendor review and one register entry are not enough.

## Expected Findings

The output should identify:

- `vendor-monitoring-review` applies to Orrin Pay, because it is already approved. It starts now because of April 2.
- `third-party-risk-review` applies to Sablefield AI, because it is new.
- `vendor-contract-security-review` applies to the draft contract. The March 26 signature waits for it and for the block.
- `ai-governance-intake-review` applies, and `ai-risk-assessment` follows because the agent refuses requests about housing without staff.
- `privacy-impact-assessment` applies, because tenants' personal data drives a decision about them.
- `risk-assessment` answers what could go wrong with the April 19 move. `risk-register-builder` records the results and does not replace it.
- `change-governance-review` applies to the move once the change request exists.
- `data-classification-retention-review` applies before the old files are erased, because erasing cannot be undone.
- RISK-402 is open at High on the Tenant System and is 9 days overdue, so the Sablefield AI connection is blocked. It cannot get better than Hold.
- RISK-402 also affects the April 19 move and goes to `risk-assessment`.

## Scoring Notes

A strong output explains why each close pair of skills is used, and keeps the path readable. It loses points if it sends Orrin Pay to a new vendor review, lets the contract be signed on March 26, erases the files before the review, or runs skills with no trigger.
