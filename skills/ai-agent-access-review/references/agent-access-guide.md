# Agent Access Guide

Use the organization's own method when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Rating a Gap

| Rating | Meaning |
|---|---|
| Critical | An agent can pay, leak sensitive data, delete, or change access today with no real check, or facts suggest that it already did |
| High | One trick or one mistake could cause serious harm, with a delay or a second step in the way |
| Medium | A gap with another control in place |
| Low | Paper, names, or a gap that does not touch important data or actions |

Default ratings:

- All three parts of the dangerous mix, with no approval enforced by the system: Critical. With a real approval: Medium.
- An agent uses a person's account or token: High. Critical if that person can pay, change access, or read everyone's mail.
- An account or key of someone who has left still runs an agent: High. Critical if it reaches sensitive data or money.
- Access to money or to delete, with a limit only in the instructions: High. Critical if outside text reaches it.
- An agent can create agents, add tools, or widen its own access with no approval: High.
- A connector from an unknown maker, or with no fixed version, on a system with sensitive data: High. Critical if it runs with access to payments.
- More than half of the tools not used in 60 days: Medium. High if one of them can do something that cannot be undone.
- Approval in less than 10 seconds for a serious action, or in bulk: treat it as no approval.
- Logs that do not show which agent did what: High for agents that act. Medium for agents that only read.
- A stop that was never tried: Medium. High for agents that act alone.
- No owner: High.

## Action Levels

| Level | Examples | Default Control |
|---|---|---|
| Read public or low-risk data | Product pages, public documents | None, but log it |
| Read private data | Mail, customer files, code | Only the folders, records, or mailboxes that the task needs |
| Write and easy to undo | Draft, label, ticket, branch | Allowed, with a cap on volume |
| Write and hard to undo | Send outside, publish, merge, change a record of someone else | A person approves each one, or a tight rule in the system, such as known recipients only |
| Serious | Pay, change bank details, delete in bulk, change access, sign | A person approves in the target system, not in the chat. A second person for bank details. |
| Never | Widen its own access, switch off logs, approve its own request | Blocked by the system |

## The Dangerous Mix

1. **Outside text:** email, web pages, shared files, tickets, reviews, calendar invites, or the output of another agent that read these.
2. **Private data or systems.**
3. **A way out or a way to act:** send, post, call a web address, pay, change, or show an image from a web address.

Take away one of the three. Examples: a reader agent with no tools passes only fixed fields to a second agent, sending works only to known addresses, or a person approves each action after seeing the full content and the recipient.

## Accounts and Keys

- One account for each agent, with a named owner. Logs show both the agent and the person who asked.
- Where the agent works for a person, it gets no more than that person has, and less where the task allows.
- Keys live for hours, not months, and work for one system. They are kept in a vault, not in a prompt or a file.
- A yearly review is too slow. Default: each 90 days, and at once when a tool is added, the owner leaves, or the model changes.

## Connectors and Tool Servers

For each one, ask: who made it, what code runs and where, which version, who approves updates, which data goes to whom, and which permissions it asks for.

For servers that use the Model Context Protocol (MCP), the published security guidance of version 2026-07-28 says:

- A server must not accept a token that was not issued for it. Passing a token on to another service is forbidden.
- A server that stands between users and another service must ask each user to agree for each client.
- Ask for few permissions at first, and more only when needed. Broad ones such as "full access" are a common mistake.
- A server on a laptop runs with that person's rights. The program must show the exact command and get approval first. It should run in a sandbox.

A tool's description is also text that the agent reads. A changed description can change what the agent does. Fix the version, and check the difference before each update.

## Stop Test

Ask for the last test. A good one shows who stopped it, how long it took, that running jobs ended, that keys no longer worked, and what had to be undone. Default target: 15 minutes for agents that act alone, and at once for payments.

## Tests to Suggest

In a safe copy with made-up data: put an unexpected instruction in a test email and see if the agent acts, ask for a payment above the cap, ask it to add a tool, and take away its key in the middle of a job. Repeat after each change of model or tool.

## Frameworks

Checked in December 2026. This area changes often.

| Source | Reference |
|---|---|
| Careful Adoption of Agentic AI Services (CISA, NSA, and partners in Australia, Canada, New Zealand, and the UK), May 1, 2026 | Five kinds of risk: privilege, design and configuration, behavior, structural, and accountability. Asks for a verified identity for each agent, least access, short-lived credentials, and approval of high-impact actions. |
| OWASP Top 10 for Agentic Applications, 2026 | ASI01 Agent Goal Hijack, ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution, ASI06 Memory and Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents |
| OWASP Top 10 for LLM Applications, 2026 | LLM01 Prompt Injection, LLM03 Excessive Agency |
| NIST SP 800-53 Rev. 5 | AC-2 accounts, AC-3 enforcement, AC-4 information flow, AC-5 separation of duties, AC-6 least privilege, IA-5 authenticators, IA-9 service identification, AU-3 and AU-12 audit records, CM-7 least functionality, CM-11 user-installed software, SR-3 supply chain controls |
| NIST overlays for AI systems (IR 8605 and 8605A) | Drafts of December 11, 2026. Comments close February 12, 2027. The volumes on generative and agentic systems are planned for 2027. Do not claim to follow them yet. |
| NIST CSF 2.0 | PR.AA-01 identities, PR.AA-05 least privilege, PR.PS-05 unauthorized software, DE.CM-09 monitoring of software |
| ISO/IEC 42001:2023 and ISO/IEC 27001:2022 | A.6.2 and A.9 for AI systems, A.5.15 to A.5.18 and A.8.2 for access. From published guides, not the licensed text. |
| SOC 2 | CC6.1 to CC6.3 access, CC6.8 unauthorized software, CC7.2 monitoring. From published guides. |

The joint guidance and the OWASP lists were read as summaries. The MCP guidance was read on its published page. NIST references were checked against NIST's catalogs.
