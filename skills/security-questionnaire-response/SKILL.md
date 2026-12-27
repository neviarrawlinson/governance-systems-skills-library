---
name: security-questionnaire-response
description: Drafts and checks your organization's answers to security, privacy, and compliance questionnaires from customers, prospects, partners, or insurers, ties each answer to current evidence, and flags answers that are untrue, overstated, or a new commitment. Use when completing a SIG, CAIQ, HECVAT, RFP security section, cyber insurance application, or custom vendor questionnaire, building an answer library, or reviewing draft answers before they are sent.
---

# Security Questionnaire Response

## Purpose

Use this skill to answer another organization's questions about your own controls, truthfully and in a way that the evidence supports.

An answer can be relied on in a contract, an insurance claim, or a dispute. Treat each one as a statement that someone may later test.

Use `third-party-risk-review` to judge answers that a vendor gave to you. Use `audit-evidence-request` for a request from your auditor. Use `control-evidence-quality-check` to review the evidence itself, `encryption-key-management-review` when an answer about encryption cannot be confirmed, and `secure-software-development-review` when an answer about secure coding cannot be. Use `certification-readiness-assessment` when a customer asks for a SOC 2 report or an ISO 27001 certificate that you do not have.

## Modes

- **Draft:** Questions and source material are provided. Write the answers.
- **Check:** Draft answers are provided. Test each one against the evidence, and write a replacement where it fails.

If some answers are drafted and others are blank, do both.

## Review Criteria

### The Request
- Who is asking, for which product or service, by when, and in which format?
- Is a confidentiality agreement in place?
- Is this an insurance application, or will the answers be attached to a contract? If so, Legal or the authorized signer must review it.

### Each Question
- What exactly is asked? Notice words such as "all", "always", "any", and "within 24 hours".
- Does it ask several things at once? Every part must be true for a plain Yes.
- Does it ask about a control today, a past event, or a future promise?

### Each Answer
- Which record supports it? Is the record current, and does it cover the product being bought?
- Does an open finding, exception, or incident contradict it?
- Does it match earlier answers to the same customer, the public website, and the contract?
- Does it describe a policy, or what is actually done? A policy alone does not support "is enforced".
- Does it say that you do something a vendor does for you, or the customer must do?

### Disclosure
- Does the answer reveal more than was asked, such as a weakness, an internal address, or another customer's name?
- Is an attached document restricted, such as a SOC 2 report or a penetration test?

## Answer Status

Give each question one status:

- **Supported:** Current evidence covers every part of the question.
- **Qualified:** The main control is in place, with a known exception or limit. The answer must state it.
- **Gap:** The control is not in place, or the required activity was not done in the period asked about. A report or test that does not cover the product being bought is a Gap for that product.
- **Commitment:** The answer promises something for the future, or beyond current contract terms. Legal or an authorized owner must approve it. As the proposed answer, state the current contract term, and mark it as waiting for approval.
- **Not Applicable:** The question does not apply to the service. State why.
- **Needs Owner:** No evidence was provided, or the evidence is too old or unclear. Name the role that can answer. Do not guess.

If several apply, use the first that fits in this order: Commitment, Gap, Needs Owner, Qualified, Supported. State the others in the Reason column.

For a question about past events, such as incidents, the status is Supported when the records establish the facts, even if the honest answer is unwelcome. Security and Legal must still approve the wording. Until they do, use "[Awaiting approved wording from Security and Legal]" as the proposed answer.

In Check mode, also mark each draft answer **Keep**, **Correct**, or **Untrue**. Untrue means that a record contradicts the answer to the question as asked, including a Yes to "all" or "only" when an exception exists. Correct means that no record contradicts it, but it is incomplete, unsupported, a new promise, reveals too much, or was left blank. If both fit, use Untrue.

## Release Decision

- **Ready to Send:** Every answer is Supported, Qualified, Gap, or Not Applicable with accurate wording, and required reviewers have approved.
- **Ready with Corrections:** Only wording needs to change. The corrected wording is provided, and it needs no new fact or approval.
- **Hold:** An answer Needs Owner, or a Commitment, an incident answer, or a restricted document needs approval.
- **Reject:** The draft contains an Untrue answer. It must not be sent as written.

If both Hold and Reject apply, use Reject and list the missing items as well.

The decision covers the whole draft. After a Hold or a Reject, a partial response may be sent with only the replacement answers whose reviewers have approved them. Say which answers can go in it.

The required reviewers are Security for every corrected answer, Legal for commitments and contract attachments, and both for incidents and for earlier answers that were wrong.

A No with a truthful explanation can be sent. An open gap does not stop the questionnaire. An untrue Yes does.

## Required Output Format

### Response Summary

Requester and Purpose:  
Product or Service in Scope:  
Mode: Draft / Check / Both  
Due:  
Answer Count: Supported / Qualified / Gap / Commitment / Not Applicable / Needs Owner  
Release Decision: Ready to Send / Ready with Corrections / Hold / Reject  
Primary Reason:

### Answers

| # | Question | Proposed Answer | Status | Draft Check | Evidence | Reason |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

The Proposed Answer column contains only wording that is safe to send. Keep internal comments in the Reason column.

### Internal Only: Issues to Fix

| Issue | Questions Affected | Required Action | Owner / Reviewer |
|---|---|---|---|
|  |  |  |  |

### Approvals Needed

List each approval, who gives it, and which answers wait for it. Write "None" if there are none.

### Documents to Share

| Document | Share? | Condition |
|---|---|---|
|  |  |  |

### Cover Note

Write a short note to the requester. State any answers that will follow later. Do not promise a date that no one has confirmed.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Do not invent controls, certifications, dates, test results, or evidence.
- Never change No to Yes because a fix is planned. Say what is in place today. Mention a planned fix only if its owner has approved the wording.
- If someone asks for an answer that the evidence contradicts, decline, and offer truthful wording that still helps the sale.
- Answer the question asked, in one to three sentences. Start with Yes, No, Partially, or Not applicable when the form allows it. Use No for a question that asks whether something is "only" or "always" true when it is not. Use Partially when a control is in place for some of what was asked.
- For a form that accepts only Yes or No, choose the option that is true for the whole question, and use the comment field for the limit.
- For a "Needs Owner" question, write "[Awaiting confirmation from role]" as the proposed answer.
- A Qualified answer must state its exception in general terms. It does not need the finding, the cause, or technical detail.
- If an earlier answer to the same customer was wrong, do not correct it silently. Security and Legal decide how to tell the customer.
- If the user asked a direct question or for a Yes that is not supported, reply in one or two sentences above the first heading.
- Do not name other customers, employees, internal systems, or open finding numbers in a proposed answer.
- The answer count must equal the number of questions.
- For long questionnaires, list every question that is not Supported, and give a count and the source for the rest.

## Reference Files

- Before writing answers, read `references/answer-guide.md` for safe wording, common traps, and document sharing rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
