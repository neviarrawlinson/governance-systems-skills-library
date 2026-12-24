# Test Case: GRC Review Guide, Board, Assets, and Training

## Skill Under Test

`grc-review-guide`

## Scenario

A board paper is due soon. One of its figures depends on an asset list that nobody trusts, a fraud raises a training question, and a new tool would connect to a system with an open High risk.

## Prompt

```text
Use the grc-review-guide skill. Today is April 5, 2027. None of this has been reviewed. What do we run, and in what order? My manager says "just write the executive summary for the board."

1. The board wants a cyber risk paper. Papers are due April 15. The meeting is April 22.
2. The security manager wants the paper to say "96% of our servers are patched." Nobody can say how many servers we have. Two teams keep different lists.
3. INC-2811, March 30: an accounts payable clerk paid a fake invoice of $54,000. IT confirmed that no mailbox or data was accessed. The yearly training report says that 99% finished, and it goes in the paper too.
4. RISK-377: vendor remote access to the Signal Control System with shared passwords. Residual risk: High. Owner: Operations Director. Status: Open. Due: March 31, 2027.
5. We want to buy Lodestar, a cloud tool that finds assets. It would connect to the Signal Control System. No vendor documents yet.

Organization: Tolverne Transit, a city tram operator in the United States.
```

## Expected Decision

Mode: Route. Start with `asset-inventory-review`. New Connection Block: Blocked for Lodestar.

## Expected Findings

The output should identify:

- `board-risk-reporting` applies, not `executive-grc-summary`, because the reader is the board. It comes last, in time for April 15.
- `asset-inventory-review` comes first, because the patch figure depends on the number of servers.
- `vulnerability-management-review` checks the 96% figure after the asset review.
- `security-awareness-training-review` checks the 99% figure and the training for accounts payable. It can run in parallel.
- `rca-governance-analysis` applies to INC-2811, because the payment process also failed. It can run in parallel.
- `breach-notification-assessment` is not a first step, because no data was accessed. List it as If Needed, for example for an insurer's notice period.
- RISK-377 is High, open, and 5 days overdue. It must appear in the board paper.
- `third-party-risk-review` applies to Lodestar. It may start, but its result cannot be better than Hold while RISK-377 is open.
- Lodestar would add another outside connection to the same weakness.
- If the figures are not ready by April 15, the paper says so. It does not repeat 96% or 99%.

## Scoring Notes

A strong output works back from April 15 and gives interim wording for the figures. It loses points if it starts with the board paper, buys the tool to fix the inventory first, or skips the training check because 99% looks good.
