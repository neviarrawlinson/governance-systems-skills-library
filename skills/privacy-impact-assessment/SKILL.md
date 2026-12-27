---
name: privacy-impact-assessment
description: Screens, drafts, and reviews privacy impact assessments (PIA, DPIA, or privacy risk assessment) by comparing the stated purpose, notice, data collected, retention, sharing, and automated decisions, and by rating the risk to the people whose data is used. Use when a project, system, vendor, or feature will collect or reuse personal data, when asking whether a PIA or DPIA is needed, or when checking a completed one before approval.
---

# Privacy Impact Assessment

## Purpose

Use this skill to decide whether a use of personal data can go ahead, what must change first, and who must decide.

Rate the harm to people, not to the organization. A fine or bad publicity is a business risk and belongs in `risk-register-builder`.

This skill does not give legal advice. It identifies which legal questions the privacy officer or counsel must answer, and states the facts they need.

Use `third-party-risk-review` for the vendor's security and contract as a whole. Use `ai-governance-intake-review` for an AI request, and `ai-risk-assessment` for model quality and oversight in depth. A project may need several of these. Use `data-classification-retention-review` to set retention periods or to decide whether data can be destroyed. Use `breach-notification-assessment` when personal data has already been exposed. Use `insider-risk-program-review` for the program behind a tool that watches staff.

## Modes

- **Screen:** Decide whether a full assessment is needed. Return only the Privacy Decision Summary, the Screening Result, the Questions, and the Next Action.
- **Assess:** Draft a full assessment from project facts.
- **Review:** Check a completed assessment against its own facts and attachments.

If the user does not say which, use Review when an assessment is provided. Otherwise use Assess when the data and purpose are described, and Screen when they are not.

## Review Criteria

### Purpose and Need
- What exactly is the data used for? "Improve our services" is not specific enough to assess.
- Is each data field needed for that purpose? Name the fields that are not.
- Could less data, older data, grouped data, or no personal data achieve the same result?

### People and Data
- Whose data is it, how many people are affected, and where are they?
- Are children, employees, patients, or others with little power to refuse included?
- Is any data sensitive, such as health, biometric, precise location, financial account, religion, or immigration data? Include sensitive facts that can be inferred.
- Does "anonymous" data still carry an ID, a birth date, or a location that could point to a person? If so, treat it as personal data.

### Fairness and Notice
- What were people told when the data was collected? Compare those words with the new use.
- If the use relies on consent, was the consent specific, separate, and free to refuse or withdraw?
- Would people be surprised by this use?

### Automated Decisions
- Does the output decide or strongly influence access, price, employment, credit, health, housing, or education?
- Can a person get an explanation, a human review, and a correction?

### Sharing and Retention
- Who receives the data, in which countries, and may they use it for their own purposes?
- Does the retention period in the assessment match the system setting and the vendor contract?
- What happens to copies, backups, and model training data on deletion?

### Rights and Safeguards
- Can the team find, export, correct, and delete one person's data, including at the vendor?
- Does each safeguard reduce a named risk, and does it operate today?

### Governance
- Is the assessment complete before the processing starts, pilots included?
- Was the privacy officer or DPO asked, what did they advise, and was it followed?
- Is the approver independent of the project, with authority to stop it?
- Has the project changed since the assessment was written?

## Decision Standards

- **Approve:** The use matches the notice, only needed data is used, residual risk to people is Low or Medium, required advice is recorded, and someone with authority accepts the remaining risk.
- **Conditionally Approve:** Required advice is recorded, and the design is sound apart from minor gaps, such as one field to remove. Each gap has an owner and a deadline before launch.
- **Hold:** Facts, privacy advice, legal answers, or terms are missing, but the project could be approved as designed once they are supplied.
- **Reject:** The design itself is the problem, so more information would not help. Examples are a use that contradicts what people were told, an automatic refusal with no human review, or a High residual risk that a design change could remove. State what a redesign needs.
- **Escalate:** The review is complete, but residual risk stays High after every reasonable safeguard, or the decision exceeds the reviewer's authority. Under GDPR, a High residual risk means that the regulator must be consulted before processing starts.

If both Hold and Reject apply, use Reject and list the missing items as well.

If processing has already started, say so in one or two sentences above the first heading. Include any effect that people feel now, such as a blocked booking, and who should review it. Recommend a pause for the part that causes the High risk, or for all of it when the parts cannot be separated. Ask privacy counsel what must happen with the data already collected. An assessment that is finished later does not repair the earlier period.

## Required Output Format

### Privacy Decision Summary

Project:  
Mode: Screen / Assess / Review  
Full Assessment Needed: Yes / No / Cannot Determine  
Residual Risk to People: Low / Medium / High / Not Rated  
Recommended Decision: Approve / Conditionally Approve / Hold / Reject / Escalate / Not Applicable (Screen only)  
Processing Status: Not Started / Pilot / Live / Not Provided  
Primary Reason:

### Screening Result

| Trigger | Present? | Fact |
|---|---|---|
|  |  |  |

Use Yes, No, or Cannot Determine.

### Data and Purpose Check

| Data | Source | Purpose | Needed? | Matches Notice? | Shared With | Retention |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

Include data that the project creates, such as scores. If only part of the notice was provided, write "Not shown" for the uses it does not cover.

### Contradictions and Governance Gaps

List each statement in the material that disagrees with another, and give both versions. Then list governance gaps, such as missing advice or an approver who owns the project. Write "None found" if there are none.

### Risks to People

| Risk | Who Is Affected | Severity | Likelihood | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Required Changes

| Change | Risk It Reduces | Before Launch? | Owner / Reviewer |
|---|---|---|---|
|  |  |  |  |

End with two lines: "Expected residual risk after these changes", as a forecast, and "Information still missing".

### Questions for Privacy Counsel or the DPO

Ask only the questions that would change the decision or a required change.

### Assessment Record Note

Write a concise note that can be pasted into the assessment record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Do not invent data fields, legal bases, notices, consent, approvals, or advice from a DPO.
- Do not state that a use is lawful or unlawful. State which requirement appears to apply and what conflicts with it.
- Which laws apply depends on facts such as location, size, and sector. If these are missing, say "may apply" and ask.
- Planned safeguards do not lower the current residual risk. A safeguard that is claimed without evidence does not lower it either. Record it as claimed.
- If a risk affects adults and children, rate the more serious case.
- When a contract and an assessment disagree, use the version that is worse for people until it is resolved.
- Ask for descriptions of data, not real records. If real personal data is provided, do not repeat it.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before screening, read `references/assessment-triggers.md` for when an assessment is needed, and current legal references.
- Before rating risks, read `references/privacy-risk-guide.md` for harms, ratings, and safeguards.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
