# AI Risk Guide

Use the organization's own scale when provided. Otherwise use this one.

## Severity

| Rating | To a Person | To the Organization |
|---|---|---|
| Low | A minor annoyance that is easy to undo | Limited internal inconvenience |
| Medium | Real stress, cost, or delay that can be overcome | Noticeable disruption, or an isolated control exception |
| High | Serious or lasting harm, loss of a home, job, income, care, or an essential service, or any significant harm to a child or a vulnerable person | Significant outage, sensitive data exposure, large loss, or likely regulatory action |

## Likelihood

| Rating | Meaning |
|---|---|
| Low | Several tested safeguards would have to fail |
| Medium | One failure or mistake could cause it |
| High | Test results show it, it has happened, or the harm happens as designed |

A small error rate over many cases is High likelihood. Multiply the rate by the volume.

## Risk Level

| Likelihood | Low Severity | Medium Severity | High Severity |
|---|---|---|---|
| High | Medium | High | Critical |
| Medium | Low | Medium | High |
| Low | Low | Low | Medium |

The overall residual risk is the highest one in either table. Do not average.

This scale includes Critical. The scale in `privacy-impact-assessment` stops at High. Do not merge the ratings from the two.

## Common AI Risks

| Area | Ask |
|---|---|
| Wrong output | How often, for whom, and who would notice? |
| Made-up content | Does anyone check facts, sources, and figures before use? |
| Unfair results | Which groups have a worse error rate, and does any input stand in for a protected trait? |
| Overreliance | Do people stop checking after it has been right for a while? |
| Prompt injection | Can outside text reach a system that can act? |
| Data leakage | Can one user's data appear to another, or leave through a tool? |
| Too much access | Could an agent read, send, pay, or delete more than its task needs? |
| Drift | Do real cases now differ from the test data? |
| Silent model change | Does the vendor update the model without telling you? |
| Supply chain | Are the base model, data, and plug-ins known? |
| Rights in content | Could the output copy protected work or reveal a secret? |
| No way back | Can the task be done by people if the system stops? |

The NIST Generative AI Profile names 12 risks: CBRN information or capabilities; confabulation; dangerous, violent, or hateful content; data privacy; environmental impacts; harmful bias or homogenization; human-AI configuration; information integrity; information security; intellectual property; obscene, degrading, or abusive content; and value chain and component integration. Consider each one for generative AI, and list only those that matter.

## Evidence Tests

- **Baseline:** compare the accuracy with the simplest rule, such as "always no". If they are close, accuracy proves little.
- **Both errors:** ask for false positives and false negatives. For a rare event, ask what share of the flagged cases was right.
- **Groups:** ask for the same figures for each group that could be harmed. A small group needs enough cases for the figure to mean something.
- **Match:** compare the place, dates, language, and population of the test data with the real use.
- **Independence:** find out who ran the test, and whether the test cases were also used for training.
- **Version:** confirm that the version tested is the version in use.

## Oversight Levels

| Level | Looks Like | Credit |
|---|---|---|
| Real | The reviewer sees the reasons and the source, has enough time, can overrule, and sometimes does | Can lower the likelihood by one step |
| Weak | The reviewer sees only the result, or has little time | None |
| Nominal | Approval in bulk, or almost never overruled with no proof that the system is right | None. Treat the system as acting alone. |

Time per case = reviewers x working seconds / cases. A review of a serious decision in seconds is Nominal.

An overrule rate near zero can mean a good model or an inattentive reviewer. Ask for a sample of cases that a second person checked without seeing the output.

## Agents

| Control | Test |
|---|---|
| Least access | List each tool and permission. Remove what the task does not need. |
| Approval gate | A person approves actions that spend money, contact people, change access, delete data, or affect a right. |
| Limits | Caps on amount, volume, and rate. The system enforces them, not the prompt. |
| Own identity | The agent has its own account, and its actions appear in the logs. |
| Outside text | Content from email, web pages, and files cannot start an action by itself. |
| Stop | A named person can stop it, and has practiced. |
| Undo | Each action can be reversed, or needs approval first. |
