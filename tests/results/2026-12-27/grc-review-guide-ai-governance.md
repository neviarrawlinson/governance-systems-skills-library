**Start with item 1, not item 4.** Hollis showed one customer's data to another, so a legal notice period may already be running, and Hollis is live again. The review for item 4 also starts today, but the customer's statement cannot be sent as worded. The three things that matter most today are switching off Hollis, keeping the vendor's AI search off before Wednesday, and stopping Thursday's payment agent connection.

### Route Summary

Mode: Route  
Start With: `breach-notification-assessment` (item 1)  
Primary Reason: A customer's home address and order history went to another customer on Saturday, April 17. Any notice period does not wait for the cause or for a sales deadline.  
New Connection Block: **Blocked** (item 2). RISK-377 is open on the order database, with High residual risk.

### Review Path

Reviews numbered 1 can all start today. They are listed by urgency.

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `breach-notification-assessment` (item 1) | Personal data was shown to the wrong person. | Nothing. Start with the facts you have. | Start Now |
| 1 | `ai-incident-review` (item 1) | The AI system did harm, and a changed prompt does not count as a fix. | Saved prompts, settings, and logs | In Parallel |
| 1 | `ai-vendor-review` (item 3) | The 2025 approval does not cover a new AI feature that reads all your files. | Vendor's notice and AI terms | In Parallel |
| 1 | `ai-agent-access-review` (item 2) | The agent would read outside emails, reach the order database, and pay up to $20,000. | List of its access, tools, and payment limits | In Parallel; cannot permit connection while blocked |
| 1 | `ai-governance-intake-review` (item 2) | This is a new AI use. | Completed intake form | In Parallel; no better than Hold while blocked |
| 1 | `privacy-impact-assessment` (item 2) | The order database holds customers' personal data, and this is a new use of it. | Which order data the agent needs, and why | In Parallel; no better than Hold while blocked |
| 1 | `risk-register-builder` (item 6) | RISK-377 is overdue and causes the block. | Update from the Head of Data | In Parallel |
| 1 | `ai-system-inventory-review` (item 4) | The customer wants a claim about all your AI by Friday, and nobody has checked the list. | Last year's list, plus the AI named in this request | In Parallel |
| 1 | `ai-testing-monitoring-review` (item 5) | "96% accurate" is an unchecked claim, and driver shifts would depend on it. | The report, test data, and model version | In Parallel; least urgent, needed before June |
| 2 | `ai-testing-monitoring-review` (item 1) | Hollis must be tested before any restart. | Result of `ai-incident-review` | Waiting |
| 2 | `ai-risk-assessment` (item 2) | The agent could move money on its own. | Intake result | Waiting; no better than Hold while blocked |
| 2 | `ai-governance-intake-review` (item 5) | Using the forecast for shifts affects drivers. | Test review result. The form can be filled in now. | Waiting |
| 3 | `ai-risk-assessment` (item 5) | Wrong forecasts could affect drivers' hours and workload. | Test review and intake results | Waiting |
| - | `third-party-risk-review` and `ai-vendor-review` (item 2) | Both apply, in parallel, if the agent is bought from a vendor. | Who makes the agent | If Needed |
| - | `user-access-review` (item 6) | It can confirm which of the 9 accounts are needed and who should own them. | Account list | If Needed |
| - | `ai-governance-intake-review` and `privacy-impact-assessment` (item 3) | They apply if someone wants the search feature on. The privacy review applies if the files hold personal data. | Result of `ai-vendor-review` | If Needed |
| - | `third-party-risk-review` (item 3) | The vendor is already approved. This applies only if its wider use has outgrown that approval. | Result of `ai-vendor-review` | If Needed |
| - | `rca-governance-analysis` (item 1) | `ai-incident-review` covers the cause. | - | Not Needed |

### Findings Carried Forward

F1 to F3 are temporary references and need real IDs. They were observed in intake, with no ticket ID supplied, and are preliminary until the named review confirms them.

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| F1 | Hollis gave a customer another customer's home address and order history on April 17. | Observed in intake (item 1) | Hollis | Not rated | Not provided | Not provided | Open | `breach-notification-assessment`, `ai-incident-review` |
| F2 | Hollis went back into use after a prompt change on April 18, with no cause or test result provided. | Observed in intake (item 1) | Hollis | Not rated | Not provided | Not provided | Open | `ai-incident-review` |
| F3 | Last year's AI list has not been compared with anything, so its completeness is unknown. | Observed in intake (item 4) | AI inventory | Not rated | Not provided | Not provided | Open | `ai-system-inventory-review` |
| RISK-377 | Nine service accounts with no owners can read everything in the order database. | Risk register (item 6) | Order database | High | Head of Data | March 31, 2027 (19 days overdue) | Open | `risk-register-builder`, `ai-agent-access-review`, `ai-governance-intake-review`, `privacy-impact-assessment` |

### Blocks and Conflicts

**Actions today** (owners are recommendations)

1. **Switch off Hollis.** First make a quick copy of the old and new prompts, the settings, the logs, and Saturday's conversation. If that takes more than minutes, switch it off first. Staff answer customers meanwhile. *Owner: head of customer support, with IT.*
2. **Start the notification assessment.** *Owner: privacy lead or counsel.*
3. **Tell the executive in charge about the Hollis incident.** That person decides whether to tell the board chair now. If the assessment confirms that sensitive data was exposed, the chair is told at once. *Owner: privacy lead or counsel.*
4. **Turn off the vendor's AI search** before Wednesday, April 21, and get the vendor's written confirmation. If the setting cannot be changed, escalate to the vendor today. *Owner: document storage administrator.*
5. **Tell Finance that Thursday's connection is off.** *Owner: Head of Data.*
6. **Hold the customer statement** and use the interim wording below. *Owner: sales director.*

**What cannot go ahead yet**

| Held | What lifts it |
|---|---|
| Restarting Hollis | `ai-incident-review` sets the restart conditions, and testing shows that they are met. |
| Connecting the payment agent on Thursday, April 22 | First, the block must lift (see below). Then the access review, intake, privacy assessment, and AI risk assessment must permit it. |
| Turning on the vendor's AI search on Wednesday, April 21 | `ai-vendor-review` permits it, and intake is done if someone wants to use it. |
| Sending "complete AI inventory and no high-risk AI" on Friday, April 23 | `ai-system-inventory-review` supports both parts of the claim. |
| Using the forecast for driver shifts from June | The test review, intake, and AI risk assessment permit it. |

**How the RISK-377 block lifts.** One of these is enough:

- **Fix:** RISK-377 is closed with validated evidence, or its residual risk falls below High on a confirmed fact.
- **Acceptance:** An authorized person accepts the risk in writing. The acceptance must be current and must name this agent's connection.

The agent would make the weakness worse, because it adds one more non-human user to a database where such accounts already have no owners. Finance can continue with made-up invoices and test data, with no link to live systems.

**Claims that the records do not support**

- **"Complete AI inventory":** Nobody has checked the list. This request alone names Hollis, the forecast model, the planned payment agent, and the vendor's AI search. Check whether each one is on it.
- **"No high-risk AI":** No ratings were provided. Hollis has exposed personal data, and two other uses could affect money or drivers' work.
- **"96% accurate":** Nobody has checked what was measured, on which data, or how large the misses were.
- **Hollis is fixed:** The only evidence is a changed prompt.

**Interim wording for the customer, usable today:**

> "We have a list of the AI systems we use, prepared in 2026. We are now checking that it is complete and reviewing the risk level of each use. Until that work is finished, we cannot confirm that the list is complete or that no use is high-risk. We will send you an update when the review is done."

Do not add a promised date until the review owner confirms one. If the customer asks about incidents, send the question to counsel.

### Handoff Note

From: intake. To: `breach-notification-assessment`.  
References: F1, F2, RISK-377. No incident ticket was provided.  
Established (reported by the requester, not yet checked against logs): On Saturday, April 17, 2027, Hollis, the website support assistant of Sandpiper Homewares (United States), told one customer another customer's home address and order history. The team changed the prompt on Sunday, April 18, and Hollis is running again.  
Open:
- F1: data shown to the wrong customer. Not rated, no owner, no due date.
- F2: back in use without a known cause or test. Not rated, no owner, no due date.
- RISK-377: nine order database accounts without owners. High, Head of Data, due March 31, 2027, overdue. It is not known whether Hollis uses one of them.

Block: Hollis should stay off until the incident review and testing are done. The separate block on the payment agent does not delay this assessment.  
Question to answer: Who must be told about this exposure, under which laws or contracts, and by when? Were other customers affected, before or after Sunday's change?

### Missing Information

- **Hollis:** Which data was shown, to how many people, and where do the affected customers live? When did staff first know?
- **Hollis and the order database:** Does Hollis read it, and through one of the 9 accounts? If so, `risk-register-builder` should reassess RISK-377 and F1 together.
- **Payment agent:** Who makes it? Does a person approve each payment? Is there a daily limit? Are there open findings on the payment system?
- **RISK-377:** Has any work been done, or any acceptance signed?
- **Vendor's AI search:** Can you switch it off yourselves? Do the files hold personal data? Are they used to train a model?
- **Customer request:** Is the statement part of a contract or a longer questionnaire? If so, add `security-questionnaire-response` in parallel.
- **Forecast model:** Is it already used for any decision about drivers?

### Recommended Next Action

The head of customer support should save the Hollis prompts, settings, logs, and Saturday's conversation, then switch Hollis off, today. The saved records go straight to the privacy lead or counsel, who starts `breach-notification-assessment` the same day.
