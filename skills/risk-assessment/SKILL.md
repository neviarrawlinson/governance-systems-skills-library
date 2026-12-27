---
name: risk-assessment
description: Performs and reviews a risk assessment for a whole system, process, project, or change in the business by setting scope, building risk scenarios, rating inherent and residual risk from evidence, comparing the result with risk appetite, and choosing treatment. Use when asked what could go wrong with a system or project, when preparing a security risk assessment or risk analysis before go-live, or when checking a completed one for missed scenarios, credited controls that do not work, averaged scores, or acceptance by the wrong person.
---

# Risk Assessment

## Purpose

Use this skill to find the risks of one defined subject, rate them from evidence, and say whether the subject can go ahead.

Use `risk-register-builder` to turn one known issue into a register entry. Send it the risks that this skill finds. Use `ai-risk-assessment` when the subject is an AI system, `privacy-impact-assessment` for harm to the people whose data is used, `fraud-risk-assessment` for theft, cheating, or false records, and `third-party-risk-review` for a vendor as a whole. Use `business-continuity-review` to judge whether recovery would work.

## Modes

- **Assess:** Build the assessment from facts about the subject.
- **Review:** Check a completed assessment against its own facts and attachments. Rate each risk again from the evidence.

If the user does not say which, use Review when a completed assessment is provided. Otherwise use Assess.

## Review Criteria

### Scope
- What is assessed, for which decision, and as of what date?
- Do the assets, data, users, locations, connections, and vendors in scope match how the subject really works? Name anything left out.
- Has the subject changed since the assessment was written?

### Scenarios
- Does each risk name a cause, an event, and an effect? "No MFA" is a weakness, not a risk.
- Are the common sources covered: attack, error, misuse by insiders, system failure, vendor failure, and events outside the organization's control?
- Do past incidents, audit findings, and scan results appear as scenarios?

### Ratings
- Does the likelihood agree with the history? An event that happened twice this year is not Low.
- Is the impact based on the worst reasonable case, not the usual case?
- Is each control that lowers a rating in place today, and does a record show that it works?

### Connections
- Do several risks depend on the same control, person, system, or vendor? If it fails, they happen together.
- Would two Medium risks together cause a High effect?

### Appetite and Acceptance
- What level does the organization accept, and who may accept more?
- Does the person who accepts have that authority, and is the acceptance written, dated, and time limited?

## Decision Standards

Choose one for the subject as a whole. Use the highest residual risk, never an average.

- **Accept:** Every residual risk is within appetite, or an authorized person has accepted it in writing.
- **Treat by Date:** At least one residual risk is above appetite, and someone with authority has accepted it until a named date while treatment is finished.
- **Treat Before Go-Live:** At least one residual risk is above appetite, known treatment would bring it within appetite, and no valid interim acceptance exists. For a subject that is already live, say which use should be limited now.
- **Hold:** The scope or the facts are too incomplete to rate the main risks.
- **Redesign:** The design causes a risk that is above appetite, and no treatment of the present design would fix it.
- **Escalate:** The assessment is complete, and the risk stays above appetite after every reasonable treatment. Someone with authority must decide.

If known facts already put one risk above appetite, do not use Hold because other facts are missing. Use the decision that the known facts support, and list the missing facts.

## Required Output Format

### Risk Assessment Summary

Subject:  
Mode: Assess / Review  
Decision Supported and Date:  
Highest Residual Risk: Low / Medium / High / Critical / Not Rated  
Risk Appetite Used: As provided, or "Default"  
Recommended Decision: Accept / Treat by Date / Treat Before Go-Live / Hold / Redesign / Escalate  
Primary Reason:

### Scope Check

| Item | In Scope? | Fact | Effect if Left Out |
|---|---|---|---|
|  |  |  |  |

List what the assessment covers and what it misses: assets, data, connections, vendors, users, and locations.

### Risk Scenarios

| Ref | Scenario | Likelihood | Impact | Inherent | Controls Credited | Residual | Above Appetite? |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

Likelihood and Impact are the inherent ratings. In Review mode, give the original rating in brackets when yours differs. Mark a scenario that you added "New", and split an original risk as R1a and R1b if it mixes two events. If the original gave no inherent rating, compare the residual rating only. If facts are missing for one scenario, rate the worst reasonable case and add "provisional".

### Control Credit Check

| Control | In Place Today? | Evidence That It Works | Credit Given |
|---|---|---|---|
|  |  |  |  |

### Combined Risks

State which risks share a cause or a control, and the combined rating. The combined rating is at least the highest single rating. Raise it one step when one failure would trigger both. It counts as a residual risk for the decision and for acceptance. Write "None found" if there are none.

### Treatment Plan

| Risk | Response | Action | Needed Before Go-Live? | Owner | Due | Expected Residual |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

Response is Reduce, Avoid, Transfer, or Accept.

### Acceptance and Authority

State who may accept each risk that is above appetite, and whether any recorded acceptance is valid.

### Problems in the Assessment

Review mode only. List each error in method or fact, and its effect. In Assess mode, write "Not applicable".

### Missing Information

List only what could change a rating or the decision.

### Assessment Record Note

Write a concise note that can be pasted into the assessment record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent assets, incidents, controls, test results, ratings, or acceptance.
- Keep the list short enough to act on. Merge risks that share a cause, an event, and a treatment. Five to twelve scenarios suit most subjects.
- A planned control does not lower the residual rating. Show its effect only under Expected Residual.
- A control that is claimed with no record earns no credit. Record it as claimed.
- Insurance pays for part of a loss. It does not make the event less likely, and it does not lower an impact on safety, customers, or legal duties.
- Do not multiply or average ratings such as Low and High. They are ranks, not measurements.
- Use money or frequency figures only when the user supplies them. Show ranges, and name the source.
- Set treatment dates before the planned go-live only if the work can be done by then. If not, say that the date must move.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before rating, read `references/assessment-guide.md` for the scales, the scenario sources, control credit, and the standards.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
