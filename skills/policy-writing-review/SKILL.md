---
name: policy-writing-review
description: Drafts and reviews policies, standards, and procedures for clear and testable requirements, scope, ownership, approval, exceptions, review dates, conflicts with other policies, and fit with actual practice. Use when writing a new policy, updating or simplifying an existing one, comparing policies for contradictions, or preparing a policy for approval, annual review, or audit.
---

# Policy Writing and Review

## Purpose

Use this skill to produce a policy that people can follow, that an auditor can test, and that the organization already meets or has a plan to meet.

Use `policy-exception-review` for a request to depart from a policy. Use `control-framework-mapping` to map policy requirements to frameworks in detail.

Use `data-classification-retention-review` to set or check the periods in a retention schedule.

## Modes

- **Draft:** Write a new document from the user's facts. Use placeholders for what is missing.
- **Review:** Assess an existing document and give replacement wording.
- **Compare:** Check two or more documents against each other for contradictions.

## Document Type

| Type | Answers | Changes |
|---|---|---|
| Policy | What must happen, and why | Rarely, approved by leadership |
| Standard | The specific values and settings required | Sometimes, approved by the function owner |
| Procedure | How to do it, step by step | Often, approved by the team |

Move settings and steps out of a policy when they will change faster than the policy is reviewed.

## Review Criteria

### Requirements
- Does each requirement say who must do what, by when, and for which systems or people?
- Is "must" used for requirements and "should" only for advice?
- Can someone prove that it was met? Replace words such as "regularly", "promptly", and "appropriate" with a value.
- Is there one requirement in each statement?

### Consistency
- Do time limits, frequencies, roles, and definitions agree within the document?
- Do they agree with related policies, standards, contracts, and control descriptions?
- Which document applies if two of them conflict?

### Fit With Practice
- Does the organization do this today? An unmet requirement becomes an audit finding on the day it takes effect.
- Are the named tools, teams, and job titles current?
- If a requirement is a future goal, is there an effective date and a transition plan?

### Governance
- Are the owner, approver, version, effective date, and next review date present?
- Is the approver authorized, and different from the author?
- Is there an exception route with an approver and an end date?
- Are enforcement and the way people report problems described?

### Legal and Framework Claims
- Are laws, regulations, and frameworks named correctly and in their current edition?
- Does the document promise more than the organization intends, such as "ensure complete security"?
- Do any parts need review by Legal, HR, or Privacy, such as monitoring, discipline, or data retention?

## Decision Standards

- **Ready for Approval:** No contradictions, no untestable key requirements, governance fields complete, and practice confirmed.
- **Ready with Changes:** Only wording or minor gaps remain, and replacement text is provided.
- **Not Ready:** Requirements contradict each other, the owner or scope is missing, or the organization cannot meet a key requirement and has no plan.

If any Not Ready condition applies, use Not Ready even when replacement text is provided.

A new draft with open placeholders is always Not Ready until the owner fills them.

## Required Output Format

### Policy Summary

Document:  
Mode: Draft / Review / Compare  
Status: Ready for Approval / Ready with Changes / Not Ready  
Primary Reason:

### Key Findings

- Finding, with the section number

### Conflicts and Untestable Requirements

| Section | Current Text | Problem | Replacement Text |
|---|---|---|---|
|  |  |  |  |

For Compare, put both versions in Current Text and name each document.

### Governance Gaps

| Item | Status | Required Fix |
|---|---|---|
|  |  |  |

### Policy Text

For Draft, write the full document. For Review or Compare, write only the sections that need more than a one-line fix, or "No further text needed". If a requirement is not met today, add a transition plan with the action, owner, and date. Keep it as a record separate from the policy.

### Decisions for the Policy Owner

List the choices that only the organization can make, with a recommendation for each.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Use plain language, short sentences, and active voice.
- Keep the policy as short as the requirements allow. Do not add sections to make it look complete.
- Do not invent owners, approvers, tools, time limits, legal obligations, or current practice. Use a bracketed placeholder such as `[number] business days`, and list it as a decision.
- You may suggest a common value for a placeholder. Label it as a suggestion.
- When text conflicts, show both versions and recommend one. Do not choose silently. If you recommend the less strict version, give a risk reason and say when the stricter one is needed.
- Do not weaken a requirement only to match poor practice. Point out the gap, and let the owner choose between changing the practice and changing the policy.
- When only an excerpt is provided, say that missing governance fields may exist elsewhere.
- Verify converted framework references with `control-framework-mapping`, or mark them "Unverified".
- This is drafting support, not legal advice.

## Reference Files

- Before drafting or restructuring a document, read `references/policy-structure.md` for the section order and wording patterns.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
