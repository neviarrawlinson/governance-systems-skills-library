# GRC Review Guide Checklist

## Route

- [ ] Every item that the user provided is matched to a review or explained.
- [ ] The first review produces facts that later reviews need.
- [ ] Each review in the path has a trigger from the material.
- [ ] Reviews that the user asked for but that do not apply are listed as Not Needed, with the reason.
- [ ] Fixed external deadlines run in parallel.
- [ ] Personal data in a vendor, AI, or change request has a privacy assessment in the path, or a reason why not.
- [ ] An incident that may have exposed data has a notification assessment that starts now.
- [ ] A new vendor, a contract, and an approved vendor each went to the right vendor review.
- [ ] A high-impact AI use has an AI risk assessment after intake.
- [ ] A figure that depends on an untested asset list waits for the asset review.
- [ ] A paper for a board goes to `board-risk-reporting`, and works back from the date that papers are due.
- [ ] A SOC report that a decision rests on has its own review.
- [ ] An exposed key has a notification assessment now, and replacing it does not wait.
- [ ] A live incident was not sent to the readiness review.
- [ ] A legal claim has a hold review now, and stopping deletion does not wait.
- [ ] A software release has a security review before the change decision, and a live weakness has its own action.
- [ ] Public access to sensitive cloud data is closed today, and the notification assessment does not wait for the cloud review.
- [ ] A serious alert that nobody opened is treated as a possible incident.
- [ ] A possible fraud goes to an independent person today, and no step in the path would warn anyone involved.
- [ ] A claim or a promised date for your own audit has a readiness review, and the claim waits.
- [ ] A duty that is overdue or due within 30 days is an action today, with its date.
- [ ] A concern about a person inside goes to counsel and HR today, is masked, and is not based on a complaint that the person made.
- [ ] A tool that watches staff waits for a privacy assessment and an insider risk review.
- [ ] A claim about AI in use waits for the AI inventory review.
- [ ] An AI feature that a vendor adds has its own review, and is off until that ends.
- [ ] An AI agent or connector has an access review before it is connected.
- [ ] An AI system that did harm is off, its evidence is saved, and a changed prompt was not accepted as the fix.
- [ ] Actions that cannot be undone wait for their review.
- [ ] A failed control with a SOX or SOC 2 effect goes to a deficiency evaluation, and no severity is named here.

## Findings

- [ ] Every open finding appears, with its source, system, owner, due date, and status.
- [ ] No rating was lowered without a new fact.
- [ ] No finding was closed without validated evidence.
- [ ] Failures that compound are recorded one by one and sent for a combined rating.
- [ ] A user-reported outage has its own monitoring finding.

## Consistency

- [ ] Exception end dates were compared with the dates of the activity they cover.
- [ ] Due dates were compared with today's date.
- [ ] System names match across records, or the difference is raised as a question.
- [ ] Claims such as "closed" and "approved" agree with the records.

## Block

- [ ] Open High and Critical residual risks were checked for every system in a new connection.
- [ ] Any risk acceptance is written, authorized, current, and covers the new connection.
- [ ] The output says what lifts the block, by a fix and by risk acceptance.
- [ ] The output says whether the new connection adds to the open weakness.

## Handoff

- [ ] The note stands on its own for someone who has not seen this conversation.
- [ ] Observations made while routing are marked as preliminary.
- [ ] Nothing presents this guide's work as the result of a named review.
