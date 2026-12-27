# AI Incident Guide

Use the organization's own plan and scale when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Severity

| Rating | Meaning |
|---|---|
| Critical | Death or serious injury, or a serious loss for many people that cannot be put right (housing, income, care, cover), or harm that is still going on and cannot be limited |
| High | Real harm to people that can be put right, an unfair pattern against a group, sensitive data exposed, or an agent that paid, sent, or deleted something important with no approval |
| Medium | Wrong outputs reached people, with small cost or delay |
| Low | Wrong outputs with no effect on anyone outside the team |

A near miss gets the rating of what would have happened, and is marked as a near miss. If nobody has counted, rate the likely harm and say so.

## Evidence That Disappears

| Save | Why |
|---|---|
| Model name and exact version, and the vendor's change notes | The vendor may have moved on |
| Prompt, settings, filters, and tool list as they were, before the "fix" | The first thing that people overwrite |
| Inputs, outputs, scores, and tool calls, with times | Often deleted after 30 days |
| The documents or data that it searched, as they were | They change each day |
| Memory of an agent | A reset wipes it |
| Who saw, approved, or overruled each output | Shows whether the check was real |
| Complaints and screenshots | Often the first sign |
| The vendor's logs | Ask in writing today |

Stop automatic deletion first. Copy, do not move. Limit who can open the copy, because it may hold personal data.

## First Steps by Kind of Incident

| Kind | First Steps |
|---|---|
| Wrong answers or decisions | Send new cases to people. Hold decisions that are not final. Find the start. |
| Unfair to a group | As above, and count by group. Tell counsel early. |
| Data shown to the wrong person | `breach-notification-assessment` now. Switch off the feature. Save the logs. |
| Hidden instruction from outside text | Switch off the tools and end the keys. Keep the message. Treat it as a security incident. |
| Agent acted with no approval | Undo what can be undone. Call the bank or the recipient. Then `ai-agent-access-review`. |
| Harmful content, or a person at risk | Get help to the person. Stop the channel. Tell the executive in charge. |
| Sudden drop after a model update | Go back to the old version if you can, or switch off. Ask the vendor for the date of the change. |

## Counting

- Working start: the last change before the first known fault.
- Compare the rate before and after. Extra cases = cases since the start x (new rate - old rate).
- Have people check a random sample, at least 50 cases where there are so many. Wrong cases = all cases of that kind x the share that was wrong in the sample. Give a range when the sample is small. For 50 cases the rate can be off by about 14 points either way.
- If the two methods agree, say so. If not, find out why.
- An estimate sets the size of the work. It does not replace a check of each case that harmed someone.

## Duties to Check With Counsel

Checked in December 2026. This area changes often.

| Duty | Who and When |
|---|---|
| Personal data exposed | Go to `breach-notification-assessment`. Its clocks may already run. |
| EU AI Act, Article 73 | The **provider of a high-risk system** reports a serious incident to the national authority at once when a link to the system is likely, and within 15 days of becoming aware. Within 10 days if a person died. Within 2 days for a widespread infringement or a serious and irreversible disruption of critical infrastructure. A first report may be incomplete. The provider may not change the system in a way that affects a later study of the cause before it tells the authority. |
| EU AI Act, Article 26(5) | The **user of a high-risk system** tells the provider first, at once, and then the importer or distributor and the authority. If it cannot reach the provider, Article 73 applies to the user in the same way. |
| What counts as serious | Death or serious harm to health, serious and irreversible disruption of critical infrastructure, a breach of EU law that protects fundamental rights, or serious harm to property or the environment (Article 3(49)) |
| When these start | The reporting chapter has applied since August 2, 2026. The rules that make a system high-risk, and Article 26, apply from December 2, 2027 (Annex III) or August 2, 2028 (Annex I products). Ask counsel what this means for an incident before then. The Commission's guidance on Article 73 was a draft at the last check. |
| Not every important use is high-risk | In insurance, Annex III names only life and health insurance for people. Fraud detection is left out of the credit entry. |
| Colorado SB 26-189 | From January 1, 2027, a covered adverse decision needs a plain explanation within 30 days of the decision, correction, and human review where commercially reasonable. Many wrong decisions can mean many late or wrong explanations. |
| Sector rules | Insurance, banking, health, medical devices, employment, and utilities have their own rules on complaints, unfair practices, and defects. Name the regulator, and ask. |
| Discrimination law | Applies to decisions made with AI. Ask counsel before you study results by group, so that the study is planned well. |
| Contracts and insurance | Customers, partners, and insurers may set short times. Read the notice clauses today. |
| California SB 53 and New York's RAISE Act | Reports by developers of the largest models only. New York's law starts on January 1, 2027. |

The EU articles were read in the Official Journal. The state lines come from published summaries.

## Restart Conditions

1. The evidence is saved.
2. The cause explains the start date, the size, and the kind of error.
3. The faulty version cannot come back, and the new version is fixed and named.
4. The new version passed a test with the failed cases, new cases like them, and a normal set. The pass mark was set first. See `ai-testing-monitoring-review`.
5. A check now exists that would have caught this within days, with a person and a stop point.
6. A serious decision has a real check by a person, for a set time at least.
7. People who were affected are being put right, with an owner and a date.
8. Notices have been decided.
9. Someone with authority, who did not build the fix, agreed in writing.

A smaller use can start when 1 to 6 and 9 are met, before 7 and 8 end, if it cannot repeat the harm.

## Common Causes Behind "The AI Was Wrong"

| Said | Ask |
|---|---|
| It hallucinated | Why did a made-up answer reach a customer with no source and no check? |
| The vendor changed the model | Why did we not know, and why was no test run? |
| The user should have checked | How much time did they have, and what did they see? |
| The data was bad | Who owns it, and what checks it? |
| It was a one-off | How many similar cases were looked at? |

## Frameworks

| Source | Reference |
|---|---|
| CoSAI, AI Incident Response Framework 1.0 (October 2025) | Save prompts, outputs, model versions, tool logs, and search data before containment. Has steps for memory, search data, and agents. |
| CISA, NSA, and NIST, Key Practices for Incident Readiness and Response (October 2026) | Voluntary, and written for developers of the most advanced models. It asks them to treat near misses seriously. |
| NIST AI RMF 1.0 | MANAGE 4.3 incidents are communicated, tracked, and recovered from. GOVERN 4.3 testing and incident identification. A draft 2.0 of December 9, 2026 is not final. |
| NIST SP 800-61 Rev. 3 and SP 800-53 Rev. 5 | IR-4 handling, IR-5 monitoring, IR-6 reporting, AU-9 protection of audit information, CP-10 recovery |
| NIST CSF 2.0 | RS.AN-03 what took place and why, RS.AN-07 evidence preserved, RS.CO-02 stakeholders notified, RC.RP-05 restored and confirmed |
| ISO/IEC 42001:2023 | A.8.4 communication of incidents, A.6.2.6 operation and monitoring, clause 10.2 corrective action. From published guides, not the licensed text. |

CoSAI's framework was read through a tool that summarizes the document. The October 2026 practices come from a news report.
