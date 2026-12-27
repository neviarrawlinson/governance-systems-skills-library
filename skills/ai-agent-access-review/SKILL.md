---
name: ai-agent-access-review
description: Reviews what AI agents, assistants, connectors, and tool servers (such as MCP servers) can read, change, send, spend, or delete, whose account they use, what outside text can steer them, which steps need a person, and how they are stopped. Use when connecting an AI agent or assistant to email, files, code, payments, or other systems, when reviewing agent permissions, tokens, or tool lists, when approving a connector or an MCP server, when an agent acted without approval, or when someone says "it only does what we tell it to" or "a human approves everything".
---

# AI Agent Access Review

## Purpose

Use this skill to decide whether each AI agent has only the access that its task needs, and whether a mistake or a trick would be stopped in time.

An agent does what the text in front of it leads it to do, with all the access that it holds. A rule in its instructions is a request, not a limit. The real limits are its account, its tools, and the systems that check it.

This skill covers access and control. Use `ai-risk-assessment` for whether the agent is good enough and fair for its use, `user-access-review` for people's accounts, `ai-vendor-review` for the supplier of an agent or connector, `encryption-key-management-review` for keys and secrets in general, `secure-software-development-review` for coding agents that merge their own work, and `ai-incident-review` when an agent has already done something wrong.

## Modes

- **Before Connecting:** The agent, tool, or connector is planned.
- **In Use:** It is running. Compare what it can do with what it did.

## Review Criteria

### What It Is For
- What is the task, in one sentence? Which systems and actions does that task need?
- Who owns the agent by name? Who may give it instructions?

### Whose Access It Uses
- Does it have its own account, or does it act as a person? Can the logs tell them apart?
- Are its keys short-lived and limited to its tools? Where are they kept?
- Does access end when the owner leaves or the project stops?

### What It Can Do
- List every tool and permission. Which were used in the last 60 days?
- Which actions cannot be undone: pay, send, delete, publish, change access, change bank details?
- Can it create other agents, add tools, or change its own permissions?

### The Dangerous Mix
- Does the same agent (1) read text from outsiders, (2) reach private data or systems, and (3) send, pay, or change something? With all three, a hidden instruction in an email can become an action.
- What does it remember, and who can write to that memory?

### Tools and Connectors
- Who made each connector? Is the version fixed, and who checks updates?
- Does it run on a staff laptop with that person's rights?

### Checks by People
- Which actions wait for a person? Does the system enforce that, or only the instructions?
- How long does the approver take for each one, and how often do they say no?

### Limits, Logs, and Stop
- Which caps on amount, volume, and rate does the system enforce?
- Do logs show the instruction, the tool, the input, and the result?
- Who can stop it, how fast, and was that tried? Does stopping also end its keys?

## Decision Standards

Give a decision for each agent, and use the strictest one for the whole.

- **Appropriate:** Its access fits its task, it has its own account, actions that cannot be undone wait for a real check or a hard limit, logs work, and a stop was tried.
- **Appropriate with Changes:** One or more gaps are High, but each has a stopgap that works now, and an owner and a date that you recommend or that someone accepted. No gap is Critical.
- **Not Appropriate:** A gap is Critical, or a High gap has no stopgap in place.
- **Cannot Determine:** The tools, the account, or the permissions are not known, and no fact shows Not Appropriate. A planned agent does not start on this answer.

**Run or Pause** is a separate answer: **Run**, **Run with Limits** (name the actions that are switched off today), **Pause Now**, or **Do Not Start**. Prefer to switch off one dangerous tool over stopping useful work. Pause the whole agent if its actions cannot be separated, or if it may be following someone else's instructions.

Give Run or Pause for each agent when they differ. A limit that you recommend is not in place yet. A limit that the system already enforces, such as read-only access, counts as a stopgap. If the owner and date are only recommended, say that someone must accept them.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. "A human approves everything" is False when an action ran without approval, and Not Proven when approvals take seconds.

Rate each gap Low, Medium, High, or Critical with the guide.

## Required Output Format

### Agent Access Summary

Scope:  
Mode: Before Connecting / In Use  
Agents Reviewed:  
Recommended Decision: Appropriate / Appropriate with Changes / Not Appropriate / Cannot Determine  
Run or Pause: Run / Run with Limits / Pause Now / Do Not Start  
Possible Incident?: Yes / No  
Primary Reason:

### Act Now

List steps for today in order, each with an owner. Save logs before you change or remove anything, unless harm is going on or is due within a day, such as a planned payment. Then stop the harm first. Write "None" if there are none.

### Agent Register

| Agent | Task | Owner | Acts As | Reads Outside Text? | Reaches Private Data? | Can Send, Pay, or Change? | Decision |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

### Access Compared with Need

| Agent | Tool or Permission | Needed for the Task? | Used Lately? | Can It Be Undone? | Keep, Limit, or Remove |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Group tools that get the same answer. Give the share of tools that were not used.

### Gap Review

| Area | What the Facts Show | Rating | Smallest Fix |
|---|---|---|---|
| Owner and task |  |  |  |
| Own account and keys |  |  |  |
| Access beyond need |  |  |  |
| Outside text plus action |  |  |  |
| Approval of serious actions |  |  |  |
| Hard limits |  |  |  |
| Connectors and tool servers |  |  |  |
| Memory |  |  |  |
| New agents and own permissions |  |  |  |
| Logs |  |  |  |
| Stop and undo |  |  |  |
| Leavers and end of project |  |  |  |

Name the agent in each row. If agents differ, show each, and give the higher rating. Write "None" under Rating when there is no gap, and "Not provided" when there are no facts. If an owner is only not mentioned, write "Not provided" and ask.

### Approval Check

| Action | Who Approves | Time per Approval | Refused | Real Check? |
|---|---|---|---|---|
|  |  |  |  |  |

Show the arithmetic. Write "Not applicable" if nothing is approved.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim. Say what the claim leaves out. If an answer is needed now, end with wording that the facts support, and leave out any step that is not done yet.

### Target Access

For each agent, list what it may read, what it may do alone, what needs approval, what it may never do, and the hard limits. This is the version to build.

### Actions

| Action | Gap It Closes | Rating | Owner | Due |
|---|---|---|---|---|
|  |  |  |  |  |

### Missing Information

List only what could change a decision, a rating, or a step for today.

### Access Record Note

Write a concise note that can be pasted into the access review or change record. Leave out keys and secrets.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Put steps for today or before a fixed date under Act Now, and the rest under Actions. Do not repeat a step.
- If Possible Incident is Yes, name `ai-incident-review` in Actions. Add `fraud-risk-assessment` if money or bank details are involved.
- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent agents, tools, permissions, logs, owners, or dates.
- An instruction such as "never pay more than $500" is not a limit. Look for the cap in the payment system.
- Read access is not harmless. An agent that can read everything and send one message can leak everything.
- Do not say that a filter or a better prompt solves hidden instructions. Lower what a tricked agent could do.
- Look at agents together. One that reads outside mail and passes notes to one that can pay has all three parts of the dangerous mix.
- If an agent changed bank details, paid, sent data, or deleted something with no approval, treat it as a possible incident. Name the call to the bank or the vendor today, and use a phone number that you already had.
- Do not ask for a key, token, or password. If one is in the request, say that it must be replaced, and do not repeat it.
- Do not write working attack text. Describe the test and let the owner run it in a safe copy.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before rating or setting target access, read `references/agent-access-guide.md` for default ratings, action levels, connector checks, stop tests, and frameworks.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
