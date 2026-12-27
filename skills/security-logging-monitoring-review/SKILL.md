---
name: security-logging-monitoring-review
description: Reviews whether an attack or misuse would be noticed in time, by checking which important systems send logs, whether sources went silent, who reads alerts and how fast, how long logs are kept, whether administrators can erase them, and whether test attacks raised an alert. Use when reviewing a SIEM, a logging policy, a managed detection provider, alert backlogs, log retention, or an incident that nobody noticed, or when someone says "we log everything" or "we are monitored 24/7".
---

# Security Logging and Monitoring Review

## Purpose

Use this skill to decide whether the organization would notice an attack or misuse in time, and whether a claim about monitoring is true.

A log that nobody reads is a record, not a control. Follow each important event from the system, to the log, to the alert, to the person who acts.

This skill reviews records and results. It does not search logs, hunt for attackers, or test systems. If an alert or a log shows possible misuse that nobody looked into, say so first: it is a possible incident, and the organization's incident plan starts today. Start `breach-notification-assessment` the same day if a stranger may have had access that could reach sensitive data. Do not wait for proof that it was reached. Use `incident-response-readiness-review` for what happens after an alert is confirmed, `rca-governance-analysis` for why one incident happened, `control-testing-workpaper` to test the log review control over an audit period, `data-classification-retention-review` for retention of other records, `privacy-impact-assessment` before watching what staff do, `insider-risk-program-review` for whether staff are watched fairly and who acts on a concern, and `asset-inventory-review` if nobody trusts the list of systems.

## Modes

- **Operation:** Check monitoring that is in use, or a claim about it.
- **Plan:** Check a policy, a design, or a new tool or provider before it is used.

## Review Criteria

### What Must Be Seen
- Which systems matter most: those that hold sensitive data, handle money, control sign-in, or face the internet?
- For each, which events matter: sign-in, failed sign-in, new administrator, changed permission, large export, changed setting, log switched off?

### Whether the Logs Arrive
- Which of those systems send these events to the central place today?
- When did each source last send something? Does anyone get an alert when a source goes silent?
- Do the clocks agree?

### Whether Anyone Acts
- Who reads alerts at night, at weekends, and on holidays?
- How many alerts came in, how many were opened, and how fast? How old is the oldest serious one that nobody opened?
- If a provider watches, which systems does it see, what does it do, and whom does it call?

### Whether It Works
- Which attacks were tested, and which raised an alert that a person acted on?
- Were alert rules added or changed after the last incident?
- Which alerts are switched off or ignored, and who agreed?

### Keeping and Protecting Logs
- How long are logs searchable, and how long can they be brought back? Which rule, contract, or policy asks for longer?
- Who can change or delete them? Are administrators watched by a log that they cannot erase?
- Do logs hold passwords, card numbers, or health details that should not be there?

## Decision Standards

- **Would Detect:** Every critical system sends the key events, serious alerts are opened within the target at all hours, tests raised alerts that people acted on, and logs are protected and kept long enough.
- **Would Detect with Gaps:** Sign-in, administrator, and sensitive data events reach a person who acts, for every critical system. Only Medium and Low issues are open, or a High issue has a working stopgap. Each has an owner and a date.
- **Would Not Detect:** Any one of these is true: a critical system sends nothing, serious alerts wait unopened beyond the target, nobody is there to act for long periods such as nights or weekends, a test of a serious attack raised no alert that anyone acted on, or the people being watched can erase the only copy.
- **Cannot Determine:** The critical systems, the sources, or the alert records are not known, and no fact shows Would Not Detect.

In Plan mode, use **Ready**, **Ready with Changes**, or **Not Ready**. Not Ready means that the plan would lead to Would Not Detect, or that facts needed to judge it are missing. A tool that adds logs but no person to act on them is Not Ready.

Use the organization's targets. If it has none, say so, use the defaults in the guide, and name them as defaults.

If a review in Operation mode includes proposals, keep that mode, and give each proposal Ready, Ready with Changes, or Not Ready under Proposals. Ready with Changes means that it solves the main problem once a named change is made.

If one critical system fails, the overall decision is Would Not Detect, but say which systems are covered. A system that is not critical does not change the decision. A serious alert is one rated Critical or High.

### Figures

- **Coverage** = critical systems that sent the key events in the last 24 hours / all critical systems. A source that went silent counts as not covered. A system that is quiet by nature needs a test event. If the input says only that a system sends logs, count it, and write "at most".
- **Alerts opened** = alerts that a person opened / all alerts. Show serious alerts on their own line.
- **Detection rate** = tests that raised an alert that a person acted on within the target / all tests. Show tests that raised an unread alert separately. If the speed is not known, count the tests that a person acted on, and write "at most".
- Give the counts and the period with every percentage.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. A part that says "all", "everything", or "24/7" and has a known exception cannot be sent. Collecting logs at all hours is not monitoring at all hours. If the claim goes to an insurer, a customer, or a regulator, say what a wrong answer could cost, such as cover that is refused or cancelled. Suggest asking for more time, and have counsel or the broker read the final wording.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Monitoring Summary

Scope:  
Mode: Operation / Plan  
Recommended Decision:  
Can the Claim Be Made?: Yes / No / Not Applicable  
Primary Reason:

### Act Now

List any alert or log that may show an incident, and any log that will be overwritten soon, with the first step. Write "None" if there are none.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim.

### Figures

| Figure | Count | Result | Target |
|---|---|---|---|
|  |  |  |  |

Show the arithmetic.

### Coverage of Critical Systems

| System | Why It Is Critical | Sends Key Events? | Last Event | Gap |
|---|---|---|---|---|
|  |  |  |  |  |

Include the log system itself: who would know if it stopped?

### Who Acts on Alerts

| Time or Type | Who Watches | Target | What Happened | Gap |
|---|---|---|---|---|
|  |  |  |  |  |

### Detection Tests

| Test | Alert Raised? | Did a Person Act? | Result |
|---|---|---|---|
|  |  |  |  |

Write "No test was provided" if there is none.

### Keeping and Protecting Logs

| Log | Searchable For | Can Be Brought Back For | Longest Need, and Its Source | Who Can Delete It? | Gap |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Proposals

| Proposal | Decision | Why | Better Choice |
|---|---|---|---|
|  |  |  |  |

Write "None" if there are none.

### Statement That Can Be Made Today

Write wording that the facts support. If a possible incident is open, give only a neutral holding reply until counsel or the incident lead agrees to more. Do not name systems that are not watched. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change a decision or a rating.

### Monitoring Record Note

Write a concise note that can be pasted into the risk or audit record. Do not name systems that are not monitored if the note will be widely shared.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent systems, counts, dates, alerts, owners, or test results.
- For an account that may belong to an intruder: save a copy of its records, then disable it and end its sessions. Do this within minutes, and do not delete the account. If saving is slow, disable it first. Then check the account that created it in the same way.
- Save logs before you change retention, restart a system, or replace a tool.
- "We have had no alerts" and "we have had no incidents" prove nothing when sources are silent or alerts are unread.
- More logs are not better detection. Start with the events that would show the attacks that matter.
- Do not call an unread alert a breach. Say what it shows and what must be checked.
- Do not write instructions for avoiding detection. Say what was missed and how to close the gap.
- A provider that watches your systems sees only what you send to it. You still own the response.
- Logs about staff can be personal data. Watching people closely, or reading their messages, needs a legal check first.
- If a password or card number appears in a log extract, do not repeat it. Treat it as exposed.
- Do not say that a law applies or was met. Say what the facts show, and send legal questions to counsel.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before judging coverage, targets, retention, or ratings, read `references/monitoring-guide.md` for key events, defaults, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
