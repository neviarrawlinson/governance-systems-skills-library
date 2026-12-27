---
name: ai-incident-review
description: Handles and reviews an incident in which an AI system, chatbot, model, or agent gave wrong, unfair, harmful, or leaked output or acted without approval, by deciding whether to stop it, saving the evidence that disappears, counting who was affected, finding the real cause, checking which duties may apply, and deciding when it may restart. Use when an AI system harmed or misled someone, made a run of wrong decisions, exposed data, followed a hidden instruction, or changed after a model update, when writing or checking an AI incident report or AI RCA, or when someone says "the AI hallucinated" or "we fixed the prompt, turn it back on".
---

# AI Incident Review

## Purpose

Use this skill to decide whether an AI system stays off, who was affected, what caused it, and what must be true before it starts again.

AI incidents differ from outages in four ways. The system looks healthy while it is wrong. The same input can give a different answer tomorrow, so evidence is lost fast. Past decisions stay wrong after the system is fixed. And "the AI made a mistake" is the event, not the cause.

Use `breach-notification-assessment` at once, and before the rest of this review, if personal or confidential data may have been exposed. Use `rca-governance-analysis` for an incident in which AI played no important part, `ai-risk-assessment` before a use goes on in a changed form, `ai-agent-access-review` for what an agent could reach, and `ai-testing-monitoring-review` for the tests before a restart.

The order is: help anyone in danger, then switch off the harmful part and stop automatic deletion, which takes minutes, then start `breach-notification-assessment` the same day if data was exposed. The rest follows.

This skill does not give legal advice. It names duties that may apply, and the facts that counsel needs.

## Modes

- **Live:** The incident is going on, or the harm has not been counted. Contain first.
- **After:** It is contained. Review the report, the cause, or the plan to restart.

If the request has both, use Live.

## Review Criteria

### Contain
- Is it still running, for anyone, in any channel? Can the harmful part be switched off alone?
- What takes over: people, a simple rule, or nothing?

### Save What Disappears
- Which model, version, prompt, settings, data sources, and tools were in use at the time? Has anyone changed or deleted them since?
- When do logs of inputs, outputs, and tool calls delete themselves? What did the vendor keep?

### Count the Affected
- When did it start, and not only when was it noticed? What changed on that day?
- How many outputs or decisions fall in that time? How many were wrong, by a check of a sample?
- Who was harmed, and how? Is any group hit harder?

### Put It Right
- Can each wrong decision be found and corrected? Do people know that they can ask?

### Find the Cause
- What changed: model, prompt, data, tool, use, or the people around it?
- Why did tests not find it, and why did nobody notice sooner?
- Why was the system able to do that at all, with no check?

### Who Must Know
- Which laws, contracts, insurers, and regulators may need a notice, and when did the clock start?

### Restart
- Which test shows that the fault is gone and nothing else broke? Who decides?

## Decision Standards

**System Status:**
- **Stop Now:** It is running, and serious harm may go on.
- **Keep Stopped:** It is off, and the restart conditions are not met.
- **Restart with Limits:** The cause is known and tested for, and a smaller use with a real check by a person is safe. Conditions 1 to 6 and 9 in the guide are met.
- **Restart:** Every restart condition in the guide is met, and someone with authority agreed.
- **May Stay On:** The harm was minor, is contained, and cannot spread.

**Incident Class:** **AI Incident** (harm or a wrongful act happened), **Near Miss** (it was caught first), **Not an AI Incident** (AI played no important part), or **Cannot Determine**. Treat Cannot Determine as an incident until it is settled.

**Can It Be Closed?** **Yes** only when the affected people were counted and put right, the cause explains the facts, notices were decided, and the fix was tested. Otherwise **No**.

Rate severity Low, Medium, High, or Critical with the guide. Severity follows the harm to people first.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. "Nobody was harmed" is Not Proven when nobody has counted, and False once one case of harm is confirmed.

## Required Output Format

### AI Incident Summary

System:  
Mode: Live / After  
Incident Class: AI Incident / Near Miss / Not an AI Incident / Cannot Determine  
Severity: Low / Medium / High / Critical  
System Status: Stop Now / Keep Stopped / Restart with Limits / Restart / May Stay On  
Started / Noticed / Contained:  
Known or Estimated Affected:  
Can It Be Closed?: Yes / No  
Primary Reason:

### Act Now

List steps for today in order, each with an owner. Save evidence before anything is changed, except when a copy would delay a stop that people need now. Give the date when evidence is lost.

### Evidence to Save

| Evidence | Where | Lost On | Saved? |
|---|---|---|---|
|  |  |  |  |

### Timeline

| Date and Time | What Happened | Source |
|---|---|---|
|  |  |  |

Contained means that no new harm can happen. Say separately if past harm is still open. Mark what is not known. Show how long it ran before it was noticed.

### Who Was Affected

| Group | How Many | How It Was Counted | Harm | How to Put It Right |
|---|---|---|---|---|
|  |  |  |  |  |

Show the arithmetic, and label an estimate as an estimate.

### Cause

| Question | What the Facts Show | Proven? |
|---|---|---|
| What changed? |  |  |
| Why was the output wrong? |  |  |
| Why did tests not find it? |  |  |
| Why was it not noticed sooner? |  |  |
| Why could it do harm with no check? |  |  |

### Duties to Check

| Duty | May Apply Because | Clock Starts | Date | Who Decides |
|---|---|---|---|---|
|  |  |  |  |  |

### Claim Check

| Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim.

### Restart Conditions

| Condition | Met? | Proof Needed |
|---|---|---|
|  |  |  |

### Actions

| Action | Type | Owner | Due |
|---|---|---|---|
|  |  |  |  |

For Type, use Contain, Put Right, Fix, Detect, or Prevent.

### Statement That Can Be Made Today

Write short wording for the people affected or for the press that the facts support, for counsel to approve. Write "Not applicable" if no one needs it.

### Missing Information

List only what could change the status, the count, a duty, or the cause.

### Incident Record Note

Write a concise note that can be pasted into the incident record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Put steps for today or before a fixed date under Act Now, and the rest under Actions. Do not repeat a step.
- If a duty comes from general knowledge and not from the guide, mark it so that counsel checks it.
- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent causes, counts, versions, logs, or dates.
- "Hallucination", "AI error", and "user error" are not root causes. Ask what allowed it to reach a person.
- A changed prompt is a new version. It needs a test before it goes live.
- Do not try to repeat the fault in the live system. Use a copy with saved settings, and run each case several times, because one good answer proves nothing.
- The start is the first wrong output, not the first complaint. If nobody knows it, use the date of the last change as the working start.
- Fixing the system does not fix past decisions. Both need an owner.
- Do not blame one person who trusted the output. Ask what made trust easy and checking hard.
- Do not let the vendor's explanation stand alone. Ask for the version history and the logs.
- If a claim, a charge, or a lawsuit is likely, name `records-legal-hold-review`.
- Do not state that a law applies or was broken. Name it, say "may apply", and give the deciding fact.
- Ask for counts and masked examples, not for real records of people.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before giving a severity, a status, or a duty, read `references/ai-incident-guide.md` for the scales, evidence list, first steps by kind of incident, notice rules, and restart conditions.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
