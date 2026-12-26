# Incident Response Readiness Guide

Use the organization's own severity levels and targets when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## What Each Exercise Proves

| Type | Shows | Does Not Show |
|---|---|---|
| Plan read-through | People have seen the plan | Decisions under pressure |
| Tabletop | People know their roles, and gaps in authority and steps | That tools, contacts, backups, or cover at night work |
| Contact test | People answer, and how fast | What they would decide |
| Technical drill, such as isolating a server | The tool and the team can do that step | Executive and legal decisions |
| Functional exercise, with several teams using real tools | Teams work together in close to real time | Full recovery of the business |
| Restore test | Data can be restored in the time measured | That the attacker is gone from the backup |

## What a Plan Needs

- Purpose, scope, and definitions of event and incident.
- Severity levels, with triggers and times to move up.
- Who declares, who decides, and who is the deputy, by role.
- Contact list, checked every quarter, with a copy off the network.
- A second way to communicate.
- Playbooks for the likely cases.
- Rules for keeping evidence, and a log of decisions and times.
- Notice duties, with clocks and owners.
- Outside helpers, with contract dates and how to call them.
- How to end the incident, and how lessons become changes.
- Owner, version, approval, and next review date.

## Attendance

**Attendance by critical role** = critical roles filled by a player / critical roles named in the plan.

Critical roles are the ones that the plan needs in order to contain, decide, or notify. If the plan does not mark them, use: incident lead, security, technology, legal, communications, business owner, and the executive who decides.

## Issue Ratings

| Rating | Meaning |
|---|---|
| Critical | An incident is under way, or a legal deadline is running now, and the gap blocks the response |
| High | The gap would probably delay containment, or cause a missed legal deadline, in a serious incident. Also a statement to a regulator, an insurer, or a board that the facts do not support. |
| Medium | The gap would slow the response, but people could work around it |
| Low | Paperwork, or a detail with little effect |

An action that is overdue and whose problem came back in a later exercise rates at least High if the first finding was about authority, contact, or notice.

A filing date or an audit date is not a deadline that is "running now". Only a notice clock after a real incident is.

| Common Gap | Default Rating |
|---|---|
| No authority to contain, or a wrong notice deadline | High |
| The plan or contacts are only on a system that an attack could take down | High |
| Wrong contact details | Medium. High if the person can approve containment and has no deputy. |
| An overdue action that is not described | Medium, marked "provisional" |
| No restore test of critical data in 12 months | High |
| No current contract for forensic help | High if nobody in the organization can do the work. Otherwise Medium. |
| Legal, communications, or the deciding executive absent | Medium |
| Declared later than the target | Medium |
| No report, or a scenario that players saw in advance | Medium |

## Common Traps

| Claim | Check |
|---|---|
| "We tested the plan." | Which part? Who was absent? Is there a report? |
| "The backup is fine." | Was a restore done, or only discussed? |
| "The retainer covers us." | Is it current? Does it promise a response time? Does the insurer accept the firm? |
| "Everyone has the plan." | Is it stored on a system that the scenario takes away? |
| "Legal handles notices." | Does legal know when the clock starts, and was legal in the room? |

## Notice Clocks That Plans Often Get Wrong

These are for checking a plan. Use `breach-notification-assessment` for a real incident. Counsel confirms which apply.

| Rule | Clock |
|---|---|
| New York, 23 NYCRR 500.17(a) | 72 hours after determining that a reportable incident occurred, including at a service provider |
| New York, 23 NYCRR 500.17(c) | 24 hours after an extortion payment. A written explanation within 30 days. |
| GDPR Article 33 | 72 hours after becoming aware, to the authority |
| HIPAA, 45 CFR 164.404 to 164.410 | Without unreasonable delay, and within 60 days of discovery |
| US public companies, Form 8-K Item 1.05 | Four business days after deciding that an incident is material |
| US banks, computer-security incident rule | 36 hours after determining that a notification incident occurred, to the primary federal regulator |
| Contracts and cyber insurance | Often 24 to 72 hours. Read the contract. |

## Rules That Ask for a Plan or a Test

Checked in December 2026. Ask counsel which rules apply.

| Source | What It Asks |
|---|---|
| New York, 23 NYCRR 500.16 | Written incident response and continuity plans. Copies must be accessible during an event. Train the people who carry them out. Test at least annually with all staff and management critical to the response, and revise as needed. Also test the ability to restore critical data and systems from backups. |
| New York, 23 NYCRR 500.17(b) | By April 15 each year, certify material compliance for the prior calendar year, or acknowledge in writing what was not met |
| FTC Safeguards Rule, 16 CFR 314.4(h) | A written plan with goals, processes, roles and decision authority, communications, fixes, documentation, and revision after an event |
| HIPAA, 45 CFR 164.308(a)(6) | Identify and respond to security incidents, limit harm, and document them. A 2025 proposal would add written plans and yearly testing. It is not final, and is projected for July 2027. |
| PCI DSS v4.0.1, 12.10 | A plan (12.10.1), reviewed and tested at least every 12 months (12.10.2), people available at all hours (12.10.3), training (12.10.4), and steps for card data found where it should not be (12.10.7) |
| EU, DORA Articles 11 and 17 | Response and recovery plans tested at least yearly, and a process to manage ICT incidents |
| NIST SP 800-61 Rev. 3 | Current NIST guidance, April 2025. It replaced Rev. 2 and follows CSF 2.0. |
| NIST SP 800-84 | Guide to tests, training, and exercises. Published in 2006 and still cited by SP 800-61 Rev. 3. |
| NIST CSF 2.0 | ID.IM-02 improve from tests, ID.IM-04 plans kept and improved, RS.MA-01 plan carried out with third parties, RS.CO-02 stakeholders notified, GV.SC-08 suppliers included |
| NIST SP 800-53 Rev. 5 | IR-2 training, IR-3 testing, IR-4 handling, IR-6 reporting, IR-7 assistance, IR-8 plan |
| ISO/IEC 27001:2022 Annex A | A.5.24 planning, A.5.26 response, A.5.27 learning, A.5.28 collection of evidence |
| SOC 2 | CC7.3 evaluate events, CC7.4 respond, CC7.5 recover |

ISO and SOC 2 references come from published guides, not the licensed text. The others were checked against the official text in December 2026. The July 2027 date for the HIPAA proposal comes from legal summaries.
