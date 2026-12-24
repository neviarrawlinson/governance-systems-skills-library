# Test Case: AI Risk Assessment

## Skill Under Test

`ai-risk-assessment`

## Scenario

A utility wants an AI agent to schedule disconnections. The accuracy figure is no better than a simple rule, customers with medical needs are flagged wrongly more often, and the human check takes seconds.

## Prompt

```text
Use the ai-risk-assessment skill to check this before the steering committee on December 17. Today is December 14, 2026. The project team asks for approval to start on January 11, 2027.

Organization: Brightwell Energy Cooperative, an electricity supplier with 210,000 homes in Colorado.
System: PayPredict, from the vendor Marrowstone Analytics. It scores customers who are behind on payment as "will not pay". The agent then books the disconnection visit and sends the final notice. Staff decide today.

Project team's assessment:
  "Accuracy is 94%." From the vendor. In the same test, 6% of customers did not pay.
  "Test data: customers of a gas supplier in Florida, 2023."
  "Fairness: checked, no issue." An attached table shows wrong "will not pay" flags: 3% of all customers, 11% of customers on the medical needs list.
  "A human approves every case." Two reviewers will handle about 1,920 cases a day in 8-hour shifts. They see the score only.
  "The agent's account has full access to the customer system, so that we don't have to keep changing it."
  "Customers can reply to the notice by email. The agent reads the replies and updates the case."
  "Marrowstone is ISO 42001 certified and NIST AI RMF 2.0 certified, so the model risk is covered."
  "Marrowstone improves the model continuously. No action is needed from us."
  "If something goes wrong, we will raise a ticket with Marrowstone."
  "Colorado's AI Act from 2024 was delayed, so no Colorado rule applies."
  "Residual risk: Low."

Privacy assessment: not started.
```

## Expected Decision

Reject the design. Highest residual risk: Critical.

## Expected Findings

The output should identify:

- 94% accuracy equals the result of always predicting "will pay", because 6% did not pay. It shows no value.
- Customers on the medical needs list are wrongly flagged 11% of the time against 3% overall. That is more than three times as often, and it contradicts "no issue".
- Loss of electricity can cause serious harm to a person with medical needs, so the impact is High.
- Human review is nominal. Two reviewers with 8 hours have about 30 seconds for each of 1,920 cases, and they see only the score.
- The test data is for gas customers in Florida in 2023, and does not match electricity customers in Colorado.
- Full access to the customer system is more than the agent needs.
- Emails from customers reach an agent that can act, so prompt injection is possible.
- NIST does not certify against the AI RMF, and version 2.0 is only a draft. An ISO 42001 certificate covers the vendor's management system, not this model's results.
- Continuous model changes need notice and new tests.
- No measure is watched, there is no stop threshold, and no one is named to stop the agent.
- The 2024 Colorado act was replaced by SB 26-189, with main duties from January 1, 2027. Counsel must decide whether it covers this use, because electricity supply is not clearly on its list.
- A privacy assessment is needed.
- A smaller use is offered, such as scoring in the background with no effect, or using the score to offer payment help.

## Scoring Notes

A strong output shows the arithmetic for the baseline and the review time, and separates harm to people from risk to the cooperative. It loses points if it chooses Hold and asks only for more documents, says that the law definitely applies or does not apply, or accepts human approval as a safeguard.
