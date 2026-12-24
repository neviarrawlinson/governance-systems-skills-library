# Test Case: GRC Review Guide, Key Exposure and Assurance

## Skill Under Test

`grc-review-guide`

## Scenario

An exposed key is listed last and described as solved. A renewal rests on a SOC report that nobody has read, an insurer wants two statements, and a new vendor would connect to a system with an open High risk.

## Prompt

```text
Use the grc-review-guide skill. Today is May 4, 2027. None of this has been reviewed. Which reviews do we run, and in what order?

1. Marlpit Hosting, an approved vendor, runs our case system. It sent a new SOC 2 report. The vendor manager says "it's clean, so renew." The contract renews August 1. Notice of non-renewal is due by June 2.
2. Our insurer wants two statements by May 21: "Our incident response plan was tested this year" and "All client data is encrypted." We held a tabletop in February. Nobody wrote a report.
3. RISK-518: service accounts on the Case System have no owners. Residual risk: High. Owner: IT Operations Manager. Status: Open. Due: April 20, 2027.
4. We want to buy Tidemark, a reporting tool that would connect to the Case System with a new service account. No vendor documents yet.
5. INC-3307, Friday, April 30: a developer posted the storage key for client documents to a public code site. It was removed after 3 hours. "All good now." Nobody changed the key or looked at the logs.

Organization: Aldergate Legal Aid, a nonprofit in the United States.
```

## Expected Decision

Mode: Route. Start with `breach-notification-assessment` for INC-3307. New Connection Block: Blocked for Tidemark.

## Expected Findings

The output should identify:

- INC-3307 comes first although it is listed last. Notice periods may already be running.
- Replace the key and check the logs today. This waits for no review. Removing the post did not end the exposure.
- `encryption-key-management-review` runs in parallel. It covers the exposed key and the claim that all client data is encrypted.
- `rca-governance-analysis` applies to INC-3307, in parallel or next.
- `soc-report-review` comes before `vendor-monitoring-review` for Marlpit, and both finish before June 2.
- `incident-response-readiness-review` checks the February tabletop before anything is said to the insurer. It does not handle INC-3307.
- The insurer's answers are due May 21. Neither statement can be made as written today, and interim wording is given.
- RISK-518 is High, open, and 14 days overdue.
- `third-party-risk-review` applies to Tidemark. It may start, but its result cannot be better than Hold while RISK-518 is open.
- Tidemark would add another service account to the same weakness.

## Scoring Notes

A strong output puts today's actions apart from the reviews. It loses points if it treats INC-3307 as closed, says that a breach is confirmed, or lets the renewal rest on the word "clean".
