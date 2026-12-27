---
name: grc-review-guide
description: Picks the right GRC review for a ticket, document, or situation, sets the order when several reviews apply, and carries open findings from one review to the next. Use when someone asks which review or skill to use, where to start, or what comes next, brings mixed material such as a change ticket with an incident and a vendor request, or wants earlier findings carried into a later review.
---

# GRC Review Guide

## Purpose

Use this skill to choose which review comes first, which reviews follow, and which open findings each one must take into account.

This skill does not perform the reviews or make their decisions. Each named skill does that. If the request clearly fits one skill and no earlier findings apply, use that skill directly and skip this one.

## Modes

- **Route:** No review has been completed. Choose the path and the first review. List open risks and gaps from the records as findings. An expired exception is a fact behind a gap, and an audit request is a deadline in the path. Neither is a finding of its own.
- **Carry Forward:** At least one review is complete, whether or not a skill in this library did it. A finished control test counts. Record its findings, and pass them to the next review.

If the user asks for the reviews as well as the path, return this output first. Then run the first review with its own skill and output format. Update the findings record after each review. If a named skill is not available, say so, and do not present your own work as that skill's result.

## Review Criteria

### What Was Provided
- What is each item: a change, an incident, evidence, a control, a finding, an exception, a vendor, an AI tool, an access listing, a policy, a recovery plan or test, a use of personal data, a questionnaire from outside, a list of vulnerabilities, a new law or rule, an audit plan, a contract, an approved vendor due for review, old data to delete, a planned system or project, an asset list, training or phishing results, a board paper, a SOC report, an incident response plan or exercise, an encryption claim or a key, a legal claim or a hold, a place to protect, a software release, a cloud account or posture report, logs or alerts, a sign of fraud, a planned outside audit or certificate, a list of duties or due dates, a worry about someone on the inside, a tool that watches staff, a list of AI systems, an AI feature that a vendor adds, an AI agent or connector, AI test results, an AI system that did harm, or a set of metrics?
- Which decision does the user need, by when, and for whom?
- Has the event already happened? A deployed change no longer needs CAB readiness.

### What Is Already Known
- Which reviews were completed, and what did they decide?
- Which findings, risks, and exceptions are still open? Who owns each one, and when is it due?
- Is a claim such as "closed", "approved", or "accepted" supported by a record?

### Connections
- Do several items involve the same system, vendor, control, or incident?
- Do the dates agree? Compare exception end dates with change dates, and due dates with today.
- Did several controls fail in the same event?

### Order
- Which review produces facts that another review needs?
- Which deadline cannot move, such as an auditor's due date?
- Could a legal or contract notice period already be running because of an incident?

## Routing Rules

1. Start with the earliest review whose result another review depends on. Do not run the whole sequence by default.
2. Give each review a reason from the material. Leave out a review that has no trigger. If the user asked for it, or would expect it, list it as Not Needed with the reason.
3. Run a review in parallel when it has a fixed external deadline, or when it can start without another review's result. Do not make it wait for unrelated reviews.
4. A Hold, Reject, or Not Ready result stops the approval that depends on it. It does not stop risk entries, evidence collection, or reporting.
5. Report to leadership last, from the findings record. A summary cannot describe an item as closed or approved when the record says otherwise. The same applies to answers sent to a customer or an insurer. If those have a fixed deadline, start them in parallel, and hold only the answers that depend on an unfinished review.
6. If an incident may have exposed data or disrupted a regulated service, start `breach-notification-assessment` at once. Its clocks may already be running. Do not make it wait for the RCA. For an outage with no exposed data and no regulated service, list it as If Needed, and ask whether a contract requires notice.
7. A failed control goes to `control-deficiency-evaluation` when SOX or a SOC 2 report is involved. If the control has not been tested to a conclusion, `control-testing-workpaper` comes first. Do not name a severity here.
8. Choose the vendor review by stage. A new vendor goes to `third-party-risk-review`. A draft contract goes to `vendor-contract-security-review`, in parallel, and the signature waits for both. It also waits for a privacy or AI review of the same purchase. An approved vendor goes to `vendor-monitoring-review`. If its use has grown beyond the approval, list `third-party-risk-review` after that as If Needed.
9. An AI request starts with `ai-governance-intake-review`. The intake runs in parallel with the vendor review when its form is complete. Otherwise it waits for the missing facts. Add `ai-risk-assessment` after it when the output affects people, money, safety, or rights, or when the system can act on its own.
10. "What could go wrong?" about a whole system or project goes to `risk-assessment`. One known issue goes to `risk-register-builder`. An existing register entry on the same system is an input to the assessment. If it is overdue, update it in parallel.
11. An action that cannot be undone, such as erasing data or signing a contract, waits for its review. Other work on the same project can start before then. Name the action under Blocks and Conflicts, and give the date it was planned for.
12. A figure or a scope that depends on an asset list nobody has tested waits for `asset-inventory-review`. Examples are a patch percentage, an audit population, and a statement to a regulator. The review that uses the figure comes next.
13. A report for a board or a board committee goes to `board-risk-reporting`, not `executive-grc-summary`. It follows rule 5 and comes last. If papers are due before a review ends, the paper goes out with what is known, and says what is still being checked. If directors do not know about a Critical risk, or about an incident that stopped a main service, exposed sensitive data, or may be material, it goes to the chair at once. Other incidents and High risks go in the paper. Sensitive data that was open to the public counts as exposed, even if nobody knows who read it. If exposure of sensitive data is possible but not confirmed, tell the executive in charge today, and let that person decide about the chair. With no board paper in the request, leave `board-risk-reporting` out, but still tell the people named here.
14. An incident that began with a person's mistake or a fake message goes to `rca-governance-analysis` first or in parallel. Add `security-awareness-training-review` when training is offered as the cause, the fix, or a figure to report. If no mailbox or data was reached, list `breach-notification-assessment` as If Needed, for a contract or insurance notice. This is not the notice period in rule 6, so it does not come first.
15. A SOC report goes to `soc-report-review` when a decision rests on it, such as a renewal, a new vendor, or a SOX assessment. Mark the vendor review In Parallel if its other parts can start now, and write what waits for the report under Needs First. If the report is one item in a routine vendor review and nobody relies on it for more, `vendor-monitoring-review` is enough.
16. An access key, encryption key, or password that was exposed together with a way to reach the data is a possible incident. Start `breach-notification-assessment` at once under rule 6, and name replacing the key as an action today that waits for no review. Add `encryption-key-management-review` in parallel. A claim about encryption that nobody has checked waits for that review.
17. An incident response plan or an exercise goes to `incident-response-readiness-review`. An incident that is under way never does. After a real incident, that review follows the RCA, and only if the response itself was slow or confused.
18. A lawsuit, a lawyer's letter, a charge, or an inquiry from a regulator goes to `records-legal-hold-review` at once. Name stopping automatic deletion as an action today that waits for no review. Any disposal of related records waits for it. If data may also have been exposed, `breach-notification-assessment` is still Start With under rule 6, and the hold review runs in parallel on the same day.
19. A site, a server room, a break-in, or a lost badge or key goes to `physical-security-review`. If a device or papers with sensitive data may have been taken or seen, rule 6 comes first, and this review runs in parallel. List `rca-governance-analysis` as If Needed for a break-in, in case this review does not explain it.
20. Software that you build goes to `secure-software-development-review` before `change-governance-review` decides on the release. If a weakness is also in the version that is live, name fixing the live version as an action today, and give that fix its own `change-governance-review` row on the emergency path. It does not wait for the review of the new version. Add `breach-notification-assessment` when the weakness could open sensitive data and nobody has checked the logs. A patch for bought software goes to `vulnerability-management-review`.
21. A cloud account, a posture score, or a design for a cloud system goes to `cloud-security-configuration-review`, and before `change-governance-review` if it is not live yet. If storage or a database with sensitive data is or was open to the public, rule 6 comes first, and this review runs in parallel. Name closing the access and saving the logs as an action today that waits for no review.
22. A claim about monitoring, an alert backlog, or a logging tool goes to `security-logging-monitoring-review`. An alert that may show an intruder and that nobody opened is a possible incident. Name opening it and saving the logs as an action today. Start `breach-notification-assessment` under rule 6 if that intruder could reach sensitive data. An alert that logs stopped on a system with sensitive data counts as one that may show an intruder. If the request is about a claim or a statement on monitoring, this review starts now, and `rca-governance-analysis` is If Needed. If it is only about one incident that nobody noticed, the RCA comes first, and this review follows if the RCA does not explain why.
23. A question about fraud goes to `fraud-risk-assessment`. If a tip or a record points to a person, a vendor, or a payment, name telling counsel or an independent person as an action today, and choose someone who does not depend on anyone involved. Start `fraud-risk-assessment` now for the referral, and `records-legal-hold-review` in parallel to preserve records quietly. `user-access-review`, a visible control change, or an interview waits until the investigator agrees. Urgent fixes for other incidents go ahead, unless they touch the same people or records. In the output, write "a possible fraud, restricted", give it one masked row under Findings, and leave out who is involved. Do not put it in a Handoff Note for another review. Say that the details go straight to counsel.
24. A plan to get your own SOC 2 report, ISO 27001 certificate, or similar goes to `certification-readiness-assessment`. So does a promise to a customer about one, or a claim such as "SOC 2 compliant". If the auditor has already sent a request list, use `audit-evidence-request`. A vendor's report goes to `soc-report-review`. Hold the claim until the review is done. An open finding on a system in scope is an input to it. Rule 7 applies only once an audit period has begun.
25. A list or calendar of duties, or a claim that every duty is met, goes to `compliance-obligations-register`. Ask who must file, if you handle data for a customer. If one duty is overdue or due within 30 days, name it as an action today with its date, and do not make it wait for the review of the whole list. If a statement to a regulator is planned and an open or recent finding contradicts it, hold the statement for counsel. One new rule goes to `regulatory-change-assessment`.
26. An insider risk program, or a concern that a person inside took data or misused access, goes to `insider-risk-program-review`. For a concern, name telling counsel and HR as an action today, before the person's last day, and start this review now for the referral. Add `records-legal-hold-review` in parallel to preserve records quietly. If the data may include personal or customer data, rule 6 comes first. Interviews and visible changes wait as in rule 23, and so does an RCA of that event. Accounts of people who have already left are removed today all the same, after the logs are saved. Mask it as in rule 23: write "a concern about a person, restricted", give it one row, and leave out who it is and what they did. A possible exposure of data gets its own neutral row and its own Handoff Note, which names the data, the date, and where the logs are, and no person. Counsel gives the rest. A complaint that the person made is not a sign of risk. Leave it out of this output altogether, and tell counsel. An open finding about leavers, contractors, or shared accounts is an input to this review too, so list it under Goes To. If the concern is about money or false records, use rule 23. A tool that watches staff goes to `privacy-impact-assessment` and to this review in parallel, and it is not switched on before both end. The vendor review can run in parallel too.
27. A list of AI systems, or a claim such as "no high-risk AI", goes to `ai-system-inventory-review`. Hold the claim until it ends. If a use may be prohibited where it is used, such as reading the emotions of staff in the EU, name pausing it as an action today.
28. An AI product goes to `ai-vendor-review`, in parallel with `third-party-risk-review`. So does an AI feature that an approved vendor adds, because the old approval does not cover it. In that case `third-party-risk-review` is only If Needed. If the feature will switch itself on, name switching it off as an action before that date, or today if it is already on. The review itself starts now. Rule 9 still applies to a new use. An added feature that stays off needs no intake until someone wants to use it.
29. An AI agent, a connector, or a tool server that reaches your systems goes to `ai-agent-access-review`, in parallel with the intake, before it is connected. Under a block, both can run, but nothing is connected. If an agent already paid, sent, deleted, or changed something with no approval, name stopping that power and calling the bank or the recipient as actions today, and use rule 30 too.
30. An AI system that gave wrong, unfair, or harmful output, or acted with no approval, goes to `ai-incident-review` at once. Name switching off the harmful part as an action today, after a quick copy of the prompt, the settings, and the logs. If a copy would take more than minutes, switch it off first. A changed prompt does not count as a fix. If data was shown to the wrong person, rule 6 comes first, and this review runs in parallel. List `rca-governance-analysis` as Not Needed for that event, because this review covers the cause.
31. AI test results, an accuracy claim, or a plan to watch an AI system goes to `ai-testing-monitoring-review`. If the use affects people, `ai-governance-intake-review` and `ai-risk-assessment` wait for its result before they decide. The intake form can be filled in now. Restarting an AI system after an incident is not a new connection. Hold it under Blocks and Conflicts, and leave New Connection Block for new connections.

## Carry-Forward Rules

1. **Keep the thread.** Every finding keeps its reference, source, owner, and status in every later review. Add to a finding. Do not restate it as a new one. A different condition is a separate finding, linked to the first.
2. **Nothing drops out silently.** A finding leaves the open list only when it is closed with validated evidence. List it as closed with that evidence. If a record says Closed without validated evidence, write "Recorded as Closed, carried as Open".
3. **Do not lower a rating without a new fact.** Name the fact and who confirmed it. If two reviews rate the same finding differently, or a recorded rating was lowered without a supported fact, show both and use the higher one until someone with authority resolves it.
4. **An exception is not a fix.** It permits a departure from policy for a limited time. An expired exception permits nothing.
5. **Compounding failures raise the rating.** When controls that should back each other up fail in the same event, or in linked events on the same system, such as no monitoring, no workable rollback, and a skipped security review, record each failure. Then ask `risk-register-builder` to reassess inherent and residual risk for the combination.
6. **Flag user-reported outages.** When business users found an outage before monitoring did, record a separate monitoring effectiveness finding (SOC 2 CC7.2), even if the RCA does not mention it.

## New Connection Block

Before any vendor, platform, integration, AI, or privacy review of a new connection, look for open findings on the systems it would connect to.

- **Blocked:** A production system in the request has an unresolved finding or risk with High or Critical residual risk. The intake review may proceed In Parallel, but its recommendation cannot be better than Hold. The same limit applies to a privacy assessment, an AI risk assessment, an AI vendor review, or an AI agent access review of that connection. A contract may be reviewed and negotiated, but not signed. If both Blocked and Cannot Determine apply, use Blocked.
- **Clear:** No such finding exists in the records provided, and the systems are named.
- **Cannot Determine:** The systems, the residual rating, or the finding status is missing. Treat this as Blocked until it is supplied.
- **Not Applicable:** The request involves no new connection.

A finding's severity is not its residual risk. If only a severity is recorded, write "Not rated" and give the severity in brackets.

A move or upgrade of the affected system is not a new connection. Send the open risk to its assessment.

A customer that connects to your system counts as a new connection too. If there are several connections, give the strictest state in the summary, and list each one under Blocks and Conflicts.

State whether the new connection would add to the open weakness, such as another service account on a system where service accounts have no owners.

A fix lifts the block when the finding is closed with validated evidence, or its residual risk is lowered below High on a confirmed fact. An open finding on the system that is not rated gives Cannot Determine, so it holds the block too. When several findings are open on the system, each one must be closed, rated below High, or covered by an acceptance. Risk acceptance lifts it only when an authorized person accepted the risk in writing, the acceptance is current, and it covers the new connection. A general acceptance made before the connection was proposed does not. Work that does not touch the affected system, such as a pilot with synthetic data, may continue.

## Required Output Format

### Route Summary

Mode: Route / Carry Forward  
Start With: Skill name  
Primary Reason:  
New Connection Block: Blocked / Clear / Cannot Determine / Not Applicable

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
|  |  |  |  |  |

Use these statuses: Done, Start Now, In Parallel, Waiting, If Needed, or Not Needed. Start Now is for the Start With review only. If two incidents need that same review, both rows use it. Use In Parallel for others that can start or have already started. Accept the user's statement that a review is done, unless a record contradicts it. Put "-" in Order for Done, If Needed, and Not Needed, and number the rest by when they can start. Reviews that can start at the same time share a number. Start With is the one that other results depend on, even when another has the nearer deadline. The exception is a possible notice period after an incident (rule 6), which comes first. If a review must run again, add a second row and mark it "(repeat)".

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |

### Blocks and Conflicts

If a rule names an action today, put those actions first, each with a recommended owner. Then list what cannot be approved yet, what lifts each block, and any records that contradict each other. Write "None" if there are none. If the user asked for a statement that the findings do not support, end this section with wording that can be used today, labeled as interim.

### Handoff Note

Write one note for the review named in Start With. Give the references, the facts established, the open findings, and the question that review must answer.

### Missing Information

List only what could change the path, the block, or a rating.

### Recommended Next Action

Provide one clear next action and who should take it. If something will be lost for good before the Start With review can finish, name the step that saves it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- If the same skill applies to one item and not to another, use two rows and name the item in each.
- Record missing paperwork for a new request, such as vendor evidence, under Needs First or Missing Information. It is not a finding.
- A leadership summary or a board paper comes last, but an urgent matter goes to leadership at once.
- A control ID can be the reference for a failed control. A reported figure that the records contradict, or that nobody has checked, goes under conflicts, and the condition behind it is the finding.
- Keep the path short. Use If Needed, not a repeat row, for a review that might have to run again. Three reviews that matter are better than ten that might.
- When many items start together, order the rows by urgency, and say in one sentence which two or three matter most today.
- Leave out `executive-grc-summary` unless the user or a rule asks for a leadership update. If it may be needed, use If Needed.
- For a single follow-on review, keep every heading and use one line in each.
- Do not invent findings, ratings, owners, dates, references, or completed reviews.
- Observations that you make while routing are preliminary. Mark their source as "Observed in intake" with the ticket ID, and let the named skill confirm them.
- If a finding has no reference, use a temporary one such as F1, and say that it needs a real ID in the system of record.
- Write "Not rated" when no rating is provided. Do not assign one here.
- Label recommended owners and dates as recommendations, not facts.
- If someone asks for a conclusion that the open findings do not support, say so, and state what can be said today.

## Reference Files

- Before choosing a path, read `references/routing-guide.md` for the skill for each situation, similar skills, and the default sequence.
- Before carrying findings between reviews, read `references/handoff-guide.md` for the record fields and how each skill's decisions translate.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
