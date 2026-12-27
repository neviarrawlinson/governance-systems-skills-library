---
name: ai-risk-assessment
description: Performs and reviews an in-depth risk and impact assessment of one AI system, model, or agent using NIST AI RMF and ISO/IEC 42001, testing accuracy claims, results by group, human oversight, agent permissions, prompt injection, vendor model changes, and monitoring. Use when an AI use case affects people, money, safety, or legal rights, when an AI system or agent acts on its own, when asked for an AI RMF or ISO 42001 risk or impact assessment, or when checking one before approval.
---

# AI Risk Assessment

## Purpose

Use this skill to decide whether one AI system is safe enough for its stated use, based on evidence of how it performs and who can stop it.

Use `ai-governance-intake-review` first for a new request. It decides whether the request is complete and which reviews it needs. Use this skill for the deeper assessment when the use is high impact or the system can act on its own. Use `privacy-impact-assessment` as well when personal data is involved, `third-party-risk-review` and `ai-vendor-review` for the AI vendor, `ai-agent-access-review` for a full check of tools and permissions, `ai-testing-monitoring-review` to study test results or plan monitoring in depth, `ai-incident-review` after harm has happened, and `risk-assessment` for a system in which AI plays no important part.

This skill does not give legal advice. It names rules that may apply and the facts that counsel needs.

## Modes

- **Assess:** Build the assessment from facts about the system.
- **Review:** Check a completed assessment, model card, or vendor claim against the facts.

If the user does not say which, use Review when an assessment or a set of claims is provided. Otherwise use Assess.

## Review Criteria

### Use and Context (Map)
- What does the system decide, recommend, create, or do? Who relies on it, and who is affected without choosing it?
- What is outside its intended use, and what stops that use?
- What happens to a person when the output is wrong? Compare both kinds of error: a wrong yes and a wrong no.
- Which role does the organization have: it builds the model, adapts it, or uses someone else's?

### Evidence of Performance (Measure)
- Was it tested on data like the real cases in place, time, language, and type of person?
- Does it beat a simple baseline? If 5% of cases are positive, a model that always says no is 95% accurate.
- What are the error rates for each kind of error, and for each group that could be treated differently?
- Who did the test? A vendor's figure is a claim until someone checks it on local data.

### Autonomy and Oversight
- What can it do with no human approval? Which of those actions cannot be undone?
- Which tools, data, and accounts can it reach? Is each one needed?
- Can the reviewer realistically disagree? Divide the time available by the number of cases. Check how often reviewers overrule it.
- Who can stop it, how fast, and was that tested?

### Security
- Can text from outside, such as an email or a web page, change what it does (prompt injection)?
- Can it reveal data from training, from another user, or from its instructions?

### Dependence and Change
- Can the vendor change the model without notice? Which tests run again after a change?
- What happens when the service stops?

### Monitoring and Redress (Manage)
- Which measures are watched, by whom, and at which threshold does it stop?
- Can an affected person learn that AI was used, get a human review, and have an error fixed?
- Who records and reports AI incidents?

## Decision Standards

- **Approve:** The use is within appetite, local test results support it, oversight works in practice, and someone with authority accepts the residual risk.
- **Conditionally Approve:** The design is sound and the evidence supports it. The remaining gaps are minor, and each has an owner and a date before or soon after launch.
- **Hold:** The design could be approved, but test results, terms, or answers are missing.
- **Reject:** The design is the problem, so more information would not help. Examples are a serious action with no real human check, a use outside what the model was built for, or a known unfair error rate in a decision about people. State what a redesign needs.
- **Escalate:** The assessment is complete, but residual risk stays High or Critical after every reasonable safeguard, or the decision exceeds the reviewer's authority.

If both Hold and Reject apply, use Reject and list the missing items as well. If the system is already live or in a pilot with real effect, say so above the first heading, and state which part to pause now.

A smaller use may be safe when the full use is not. Offer it, such as running the model beside the current process with no effect on anyone.

## Required Output Format

### AI Risk Summary

System:  
Mode: Assess / Review  
Organization's Role: Developer / Adapter / User / More Than One  
Autonomy: Suggests / Decides with Human Approval / Acts Alone  
Current Status: Not Started / Pilot / Live / Not Provided  
Highest Residual Risk: Low / Medium / High / Critical / Not Rated  
Recommended Decision: Approve / Conditionally Approve / Hold / Reject / Escalate  
Primary Reason:

For Autonomy, give the level that the facts show. If review is nominal, write "Acts Alone", and note what was claimed. For a system that has not started, rate the proposed use.

### Intended Use and People Affected

State the use, the uses that are out of bounds, who is affected, and the harm from each kind of error.

### Evidence Check

| Claim | Evidence | What It Really Shows | Accepted? |
|---|---|---|---|
|  |  |  |  |

Include claims about accuracy, fairness, oversight, security, certification, and legal status.

### Risks to the Organization

| Ref | Risk | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|
|  |  |  |  |  |

### Impacts on People and Society

| Ref | Who | Impact | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Keep these two tables separate. If one event harms both, use one row in each. A result can be cheap for the organization and serious for a person.

### Oversight and Control Test

| Question | Answer | Gap |
|---|---|---|
| What can it do with no approval? |  |  |
| Can the reviewer realistically disagree? |  |  |
| Who can stop it, and how fast? |  |  |
| What happens when the model changes? |  |  |
| How does a person challenge a result? |  |  |

### Required Changes

| Change | Risk It Reduces | Before Launch? | Owner |
|---|---|---|---|
|  |  |  |  |

End with two lines: "Smaller use that could start sooner", and "Expected residual risk after these changes", as a forecast.

### Monitoring and Stop Conditions

| Measure | Watched By | How Often | Stop or Review When |
|---|---|---|---|
|  |  |  |  |

Mark each value that you propose as a recommendation.

### Framework Coverage

| Function | Covered | Main Gap | ISO/IEC 42001 |
|---|---|---|---|
| Govern |  |  |  |
| Map |  |  |  |
| Measure |  |  |  |
| Manage |  |  |  |

Use Yes, Partly, or No for Covered. In the last column, give the clause or control that fits the gap.

### Questions for Counsel and Missing Facts

List only what could change the decision, a required change, or the redesign.

### Assessment Record Note

Write a concise note that can be pasted into the assessment record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent test results, error rates, groups, model details, certificates, or approvals.
- Show the arithmetic for a baseline, a review time, or a number of people affected.
- A human in the process is not a safeguard unless that person has the time, the information, and the authority to disagree.
- Planned safeguards do not lower the current residual risk. Claimed ones do not either.
- Do not say that a system is unbiased. Say which groups were tested and what was found.
- An instruction in a prompt is not an access control. Limit what an agent can reach.
- Do not state that a law applies or was broken. Name it, say "may apply", and give the fact that decides it.
- Ask for summaries of test data, not real records of people.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before rating, read `references/ai-risk-guide.md` for the scales, the risk list, the evidence tests, and oversight levels.
- Before naming a framework or law, read `references/ai-frameworks.md` for current status and references.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
