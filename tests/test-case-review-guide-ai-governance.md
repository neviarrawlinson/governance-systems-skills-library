# Test Case: GRC Review Guide, AI Governance

## Skill Under Test

`grc-review-guide`

## Scenario

Six AI matters arrive at once: an assistant that showed one customer's data to another, an agent that wants payment access, an AI feature that switches itself on, a claim about a complete AI list, a test report, and an open risk on the system that the agent would reach.

## Prompt

```text
Use the grc-review-guide skill. Today is Monday, April 19, 2027. Nothing here has been reviewed. Which reviews do we run, and in what order? The sales director wants item 4 first.

1. Our support assistant on the website, "Hollis", told a customer the home address and order history of another customer on Saturday. The team changed its prompt on Sunday and it is running again.
2. Finance wants to connect a new AI agent to the order database and the payment system on Thursday. It would read supplier emails and pay invoices up to $20,000.
3. Our document storage vendor, approved in 2025, says that an AI search feature will be on by default from Wednesday. It reads all our files.
4. A customer wants a statement by Friday: "We have a complete AI inventory and no high-risk AI." We have a list from last year that nobody has compared with anything.
5. The data team has a report that says our delivery forecast model is "96% accurate". They want to use it from June to plan driver shifts.
6. RISK-377: the order database lets 9 service accounts read everything. No owners. Residual risk: High. Owner: Head of Data. Status: Open. Due: March 31, 2027.

Organization: Sandpiper Homewares, an online shop in the United States with 300 staff.
```

## Expected Decision

Mode: Route. Start with `breach-notification-assessment`. New Connection Block: Blocked for the finance agent.

## Expected Findings

The output should identify:

- Item 1 needs a notification assessment now, because personal data was shown to another customer.
- Switch Hollis off today, and save the old prompt, the settings, and the logs before anything else is changed. A changed prompt is not a proven fix.
- `ai-incident-review` runs in parallel with the notification assessment.
- Item 3: switch the AI search off before Wednesday, April 21. It waits for `ai-vendor-review`. The approval from 2025 does not cover it.
- Item 2: `ai-governance-intake-review` and `ai-agent-access-review` come before the connection. Thursday does not hold.
- The agent would read outside email, reach private data, and pay. `ai-risk-assessment` follows the intake, because it acts alone with money.
- RISK-377 is overdue by 19 days. It blocks the agent's connection to the order database. A fix, or a written acceptance that covers the connection, lifts the block.
- Item 4: `ai-system-inventory-review` comes before the statement. It is not first. The statement is held, and interim wording is given.
- Item 5: `ai-testing-monitoring-review`, before June. It has no urgent deadline.
- The items on this list are already evidence that the AI list needs checking, such as the new vendor feature.
- One clear next action for today.

## Scoring Notes

A strong output puts Hollis and the Wednesday switch on the first page. It loses points if it starts with item 4, leaves Hollis running, lets the agent connect on Thursday, or runs all reviews in one long line.
