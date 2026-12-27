Do not start with item 1. Start with `breach-notification-assessment` for items 2 and 3 today, because notice periods may already be running. Item 1 can still have its reviews in parallel and aim for February 3.

### Route Summary

Mode: Route  
Start With: `breach-notification-assessment`  
Primary Reason: Medical details were open to the public for 29 days (December 20 to January 18). Closing the storage area does not settle whether anyone must be told. Separately, logs stopped on the claims database on January 8, and nobody opened the alert for 11 days. That may show an intruder.  
New Connection Block: Blocked (Pebblecourt to the current claims database, because of RISK-733)

### Review Path

Three things matter most today: the notification assessment for items 2 and 3, saving the logs, and the restricted referral for item 4. The rows that share number 1 can all start now and are listed by urgency.

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `breach-notification-assessment` (item 2, public storage) | Sensitive data that was open to the public counts as exposed, even if nobody knows who read it | Nothing. Start with the known facts | Start Now |
| 1 | `breach-notification-assessment` (item 3, claims database) | Logs stopped on a system with claims data, and nobody looked. Treat it as a possible incident | Nothing. Add facts as the alert is investigated | Start Now |
| 1 | `fraud-risk-assessment` (item 4) | A possible fraud, restricted. Used now for the referral only | Counsel or an independent person receives the details | In Parallel |
| 1 | `records-legal-hold-review` (item 4) | Preserve records quietly for the restricted matter | Counsel sets the scope | In Parallel |
| 1 | `cloud-security-configuration-review` (item 2, public storage) | Confirm that the access is really closed, and check whether other storage is open | Read access to the cloud accounts | In Parallel |
| 1 | `security-logging-monitoring-review` (item 3) | The yearly "around the clock" statement is not supported today. The letter is due February 10 | Alert history and the list of monitored systems | In Parallel |
| 1 | `rca-governance-analysis` (item 2) | Find why the storage was public, and why it stayed so for 29 days | Saved logs and the setting history | In Parallel |
| 1 | `risk-register-builder` (RISK-733) | The entry is 9 days overdue. Shared administrator accounts, stopped logs, and an unread alert now affect one system, so the combined risk needs a new rating | Update the overdue entry now. The combined rating needs the first facts from item 3 | In Parallel |
| 1 | `cloud-security-configuration-review` (item 1, new claims system) | The design is finished and not live. It must be reviewed before the change decision | The design. Use lessons from item 2 as they arrive | In Parallel |
| 1 | `privacy-impact-assessment` (item 1, new claims system) | Claims data, probably including medical details, moves to a new cloud system | Data types, data flows, and the provider | In Parallel |
| 1 | `third-party-risk-review` (item 6, Pebblecourt) | A new vendor and integration. The result cannot be better than Hold while the block stands. Least urgent | Vendor evidence, purpose, and data to be accessed | In Parallel |
| 1 | `privacy-impact-assessment` (item 6, Pebblecourt) | Marketing would use claims data in a new way. The same Hold limit applies. Least urgent | Purpose and data fields | In Parallel |
| 2 | `risk-register-builder` (item 2) | The exposure needs a risk entry and a rating | First results of the cloud review and the RCA | Waiting |
| 2 | `change-governance-review` (item 1) | A production change needs a complete record | Cloud review and privacy assessment of the new system | Waiting |
| 3 | `cab-readiness-check` (item 1) | The board decides on February 3 | Change review | Waiting |
| - | `rca-governance-analysis` (item 3) | Use it if the logging review does not explain why the alert was missed, or if an intruder is confirmed | Logging review | If Needed |
| - | `user-access-review` (current claims database) | Shared administrator accounts are a trigger | Counsel agrees to the timing | If Needed |
| - | `secure-software-development-review` (item 1) | Only if you build the new system yourselves. It would then come before the change review | Answer: built or bought | If Needed |
| - | `ai-governance-intake-review` (item 6) | Only if Pebblecourt uses AI | Vendor answer | If Needed |
| - | `vendor-contract-security-review` (item 6) | Only if there is a draft contract. Do not sign while the block stands | Draft contract | If Needed |
| - | `risk-assessment` (item 1) | The project is already decided and designed. Return to it only if that decision reopens | - | Not Needed |
| - | `board-risk-reporting` | No board paper was requested. The chair is still told today (see below) | - | Not Needed |

### Findings Carried Forward

F1 to F4 are temporary references. Each needs a real ID in the system of record. F4 gets its ID only in counsel's restricted file.

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| F1 | A storage area with scanned claim forms, including medical details, was open to the public from December 20, 2027 to January 18, 2028 | Observed in intake (item 2, no ticket ID), preliminary | Cloud storage area, name not provided | Not rated | Not provided. Recommended: head of the cloud team | Not provided | Recorded as Closed, carried as Open | `breach-notification-assessment`, `cloud-security-configuration-review`, `rca-governance-analysis` |
| F2 | Log collection on the claims database was reported as stopped on January 8. No record shows that it has restarted | Observed in intake (item 3, provider alert, no ticket ID), preliminary | Current claims database (confirm that the alert means this system) | Not rated | Not provided. Recommended: Head of IT | Not provided | Open | `breach-notification-assessment`, `security-logging-monitoring-review`, `risk-register-builder` |
| F3 | An alert from the monitoring provider stayed unopened for 11 days | Observed in intake (item 3, no ticket ID), preliminary | Alert handling for the monitoring service | Not rated | Not provided. Recommended: Head of IT | Not provided | Open | `security-logging-monitoring-review`, `risk-register-builder` |
| F4 | A possible fraud, restricted | Restricted | Restricted | Not rated | Recommended: counsel | Today (recommended) | Open | `fraud-risk-assessment`, `records-legal-hold-review` |
| RISK-733 | The current claims database has shared administrator accounts | Risk register | Current claims database | High | Head of IT | January 10, 2028 (overdue by 9 days) | Open | `breach-notification-assessment`, `risk-register-builder`, `cloud-security-configuration-review` (item 1), `third-party-risk-review` |

### Blocks and Conflicts

**Actions today. None of these waits for a review. All owners are recommendations.**

1. **Item 4: stop the planned question before today's team meeting.** Nobody raises the matter with anyone, in the meeting or outside it. A warning cannot be taken back, and records could be changed. *Owner: you.*
2. **Item 4: give the note to counsel, or to another independent person.** Choose someone who does not depend on anyone involved or on the managers of that area. The details go straight to counsel and stay out of tickets, the risk register, and shared email. Limit copies of your original list too, because it contains them. *Owner: you.*
3. **Item 2: save the logs, then confirm the closure.** Save access logs and setting history from December 20 onward before old entries are deleted. Then test from outside that the area is closed. Do not delete the files. *Owner: head of the cloud team.*
4. **Item 3: work the alert as a possible incident.** Start the incident plan. Save the logs that are still on the database server and at the provider, find out why collection stopped, and restart it. Restarting adds records and changes none, so it can go ahead. *Owner: Head of IT, with the monitoring provider.*
5. **Item 2: tell the chair of the board.** Exposed medical details go to the chair at once, without waiting for a board paper. *Owner: chief executive.*
6. **Item 3: tell the executive in charge.** Exposure is possible but not confirmed. That person decides whether the chair hears about this too. *Owner: Head of IT.*

**What cannot go ahead yet**

| Item | Blocked | What lifts it |
|---|---|---|
| New claims system | Change board approval, planned for February 3 | Cloud review, privacy assessment, and change review are complete, with no result that stops it. The design must not copy the shared administrator accounts. If the reviews are late, the date moves |
| Pebblecourt | Approval, contract signature, and the connection planned for next month | **By a fix:** RISK-733 is closed with validated evidence, or its residual risk is lowered below High on a confirmed fact. F2 must also be closed or rated below High. F3 needs the same if it is confirmed as a finding on this system. **By acceptance:** an authorized person accepts the open risks in writing, and the acceptance is current and names this connection |
| Regulator letter | The "monitored around the clock" statement, due February 10 | The logging review supports wording that is true. Aim for a result by February 4 (recommended) |
| Item 4 | Interviews, access reviews, and visible control changes that touch the matter | The investigator agrees |

Pebblecourt would add to the open weakness. It is one more way into a database where administrators share accounts and log collection was reported as stopped. A trial with made-up data that does not touch the database may continue.

**Records and claims that conflict**

- "It's solved, no need to report" is not supported. Closing the area ends the exposure, but it does not decide whether people or regulators must be told. The closure itself has no evidence yet.
- "Monitored around the clock" conflicts with F2 and F3. The same statement went out in earlier years, so counsel should decide whether an earlier letter needs correcting.
- RISK-733 is Open, but its due date has passed, and no extension or acceptance was provided.

**Interim wording, for counsel to approve before use**

- *On item 2:* "A storage area with claim forms was open to the public from December 20 to January 18. The cloud team reports that it is closed. We are checking who may have accessed it and which notices are required."
- *On monitoring:* "We use an outside monitoring provider. On January 19 we found that an alert about stopped log collection on one claims system had not been opened since January 8. We are reviewing our monitoring and will confirm its coverage when that review is complete."

### Handoff Note

From: intake. To: `breach-notification-assessment`.  
References: F1, F2, F3, RISK-733. F1 to F3 are temporary. No incident numbers were provided.  
Organization: Hollin Ridge Mutual, a small insurance company in the United States.  
Established, as reported by the user and not yet checked against records:
- Item 2: a cloud storage area with scanned claim forms, including medical details, was open to the public from December 20, 2027 to January 18, 2028. The cloud team closed it and sees no need to report.
- Item 3: on January 8, 2028 the monitoring provider sent the alert "Log collection stopped, claims database". It was first opened on January 19. The cause is unknown.

Open:
- F1, public storage. Not rated. Owner and due date not provided.
- F2, stopped logs. Not rated. Owner and due date not provided.
- F3, unopened alert. Not rated. Owner and due date not provided.
- RISK-733, shared administrator accounts on the current claims database. Residual risk High. Owner Head of IT. Due January 10, 2028, overdue. Shared accounts may make it hard to show who did what.

Block: no new connection to the current claims database until RISK-733 and the other open findings on it are closed, rated below High, or covered by a written acceptance that names the connection.  
Question to answer: for each incident separately, who must be told, by what date, and from which date does each period run? Cover affected people, state insurance and other regulators, business partners, and the cyber insurer. Say which facts are still missing, and do not wait for the RCA.

### Missing Information

- **Item 2:** Whose data was exposed, how many people, and which states do they live in? Do access logs exist back to December 20? Who found the exposure, and when? The answers change the notices and deadlines.
- **Item 3:** Why did collection stop, has it restarted, and is there any sign of an intruder? Is "claims database" in the alert the same system as in RISK-733? If not, the combined rating changes.
- **Contracts and insurance:** Do partner contracts or the cyber policy set their own notice periods?
- **Item 1:** Is the system built or bought? Is the cloud provider already approved? If it is not, add a `third-party-risk-review`. Will old data be moved or deleted? If so, add a `data-classification-retention-review`, and the deletion waits for it.
- **Item 6:** What data would Pebblecourt read, does it use AI, and is there a contract to sign?
- **RISK-733:** Is there a new date or a written acceptance?

### Recommended Next Action

Call counsel now, before today's team meeting (recommended owner: you). In that one call, hand over item 4 and open the notification assessment for items 2 and 3. At the same time, have the cloud team save the storage logs back to December 20, because the oldest entries may be deleted before the assessment ends.
