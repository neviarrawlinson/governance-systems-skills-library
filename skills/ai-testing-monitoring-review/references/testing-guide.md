# AI Testing and Monitoring Guide

Use the organization's own method when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Arithmetic

Name the serious case first, such as "urgent message" or "unsafe answer".

| Figure | Formula |
|---|---|
| Accuracy | right answers / all cases |
| Simplest rule | the share of the larger group. If 3% are urgent, "never urgent" is 97% accurate. |
| Miss rate | serious cases not found / all serious cases |
| False alarms | flagged cases that were wrong / all flagged cases |
| Expected misses in live use | live cases x share that is serious x miss rate |

**A test often has more serious cases than real life.** The miss rate carries over. The share of alarms that are right does not. Work it out again with live numbers: right alarms = live serious cases x (1 - miss rate). Wrong alarms = live other cases x (wrong flags in the test / other cases in the test).

## How Sure Can We Be?

The table gives the range in which the true rate may well lie (95% interval, exact method).

| Seen in the Test | Rate | Range |
|---|---:|---|
| 3 of 12 | 25% | 5% to 57% |
| 5 of 20 | 25% | 9% to 49% |
| 10 of 50 | 20% | 10% to 34% |
| 20 of 100 | 20% | 13% to 29% |
| 40 of 200 | 20% | 15% to 26% |

- For other counts, use an exact method, or the nearest row and say that it is rough.
- If cases were also used to build the system, count again without them. If their results are not known, ask for them.
- **No failures seen:** the true rate can still be up to about 3 / number of tests. 50 tries with no failure leave up to about 6%. 300 leave up to about 1%.
- Fewer than 10 serious cases in a group: do not judge the group. Say so. With 10 to 29, call the result a rough sign.
- Default minimum: 100 serious cases in total, and 30 in each group that matters, for a use that affects people. For a low-risk use, 30 in total.
- Default pass mark for the miss rate: no worse than people do today, and at most 5%. The person who owns the risk sets the real one.
- When serious cases are rare, collect old ones from a longer time. Do not lower the minimum without saying so.

## Rating a Gap

| Rating | Meaning |
|---|---|
| Critical | People are likely being harmed now by an error that nobody counts |
| High | The result cannot be trusted for a decision that affects people, or nobody would notice a serious drop |
| Medium | A gap with another check in place, or a use that does not affect people |
| Low | Paper or wording |

Default ratings, for a use that affects people. Go one step lower for a use that does not:

- The serious error was not counted, or is hidden inside accuracy: High.
- The system is live, and its miss rate in the test was above the pass mark, or above 10% with no mark: Critical.
- Test cases were also used to build, tune, or prompt it: High.
- The version in use was not tested: High.
- A group that makes up more than 10% of real cases is missing, or too small to judge: High.
- Fewer than 30 serious cases in total: High.
- No pass mark before the test: Medium.
- Right answers set by one person: Medium.
- Another model graded the answers, and nobody checked a sample: High.
- No tests with tricks for a system that reads outside text or can act: High.
- Live errors are not measured: High.
- An alert on quality that nobody opened within 2 working days: High. Critical if someone may be at risk because of it.
- A measure with no stop point, or no person with the power to stop: High.

## Tests by Kind of System

| System | Test |
|---|---|
| Sorts or scores | Miss rate, false alarms, each group, and the cut-off score |
| Writes text or answers | Share of answers with a serious error, made-up facts, missing warnings, refusals that should not happen. Run each case at least 3 times. |
| Uses your documents | Does it find the right source, does the answer match it, and does it say so when nothing is found? |
| Acts | Right tool, right target, stays inside limits, stops when told, and hidden instructions in outside text |
| Works with a person | Do people and the system together do better than people alone? Do people catch planted errors? |

## When to Test Again

A new model or version, a new prompt or setting, a new data source, a new tool, a new group or language, a new use, a drop in live quality, and at least once a year. If the vendor can change the model with no notice, run a fixed set of cases each week and compare.

## Watching It Live

NIST AI 800-4 (March 2026) describes six kinds of monitoring. Most teams have only the second.

| Kind | Asks | Example |
|---|---|---|
| Functionality | Does it still work as intended? | A person checks 50 random cases each week |
| Operational | Is the service up and steady? | Uptime, speed, cost |
| Human factors | Do people use it well? | How often they overrule it, and time per check |
| Security | Is it attacked or misused? | Odd requests, tool calls outside the plan |
| Compliance | Does it follow the rules? | Notices sent, logs kept |
| Large-scale impacts | What does it do to people more widely? | Complaints by group |

- Check cases that were **not** flagged. That is where the misses are. If misses are rare, 50 cases will often show none. Use about 300, or find them another way, such as complaints and outcomes.
- Watch the mix of what comes in. A new language or a new kind of case is an early sign.
- Set a normal level in the first month, a level to look, and a level to stop.
- An overrule rate near zero is a question, not good news.

## Frameworks and Rules

Checked in December 2026. This area changes often.

| Source | Reference |
|---|---|
| NIST AI RMF 1.0 | MEASURE 1 methods, MEASURE 2 evaluation (2.3 performance, 2.4 in production, 2.7 security, 2.11 fairness), MEASURE 3 tracking, MANAGE 4 monitoring after launch. A draft 2.0 of December 9, 2026 is not final. |
| NIST, Practices for Automated Benchmark Evaluations of Language Models | An initial public draft. Comments closed March 31, 2026. No final version was found. |
| NIST SP 800-53 Rev. 5 | CA-7 continuous monitoring, CA-8 penetration testing, CM-3 change control, CM-4 impact analyses, SA-11 developer testing, SI-4 system monitoring |
| NIST CSF 2.0 | ID.IM-01 and ID.IM-02 improvements from evaluations and tests, DE.CM-09 monitoring of software |
| ISO/IEC 42001:2023 | Clause 9.1, A.6.2.4 verification and validation, A.6.2.6 operation and monitoring, A.6.2.8 event logs. From published guides, not the licensed text. |
| EU AI Act, high-risk systems | Article 15 accuracy and robustness, Article 72 monitoring by the provider, Article 26(5) monitoring by the user. The high-risk duties apply from December 2, 2027 (Annex III) or August 2, 2028 (Annex I products). Ask counsel whether and when they apply. |
| Banking, SR 26-2 (April 17, 2026) | Replaced SR 11-7 on model risk. Generative and agentic AI are outside its scope, by a footnote. Other models are inside. |
| Employment rules in New York City and California | A yearly independent bias audit in New York City. In California, testing for bias counts in a defense. |
