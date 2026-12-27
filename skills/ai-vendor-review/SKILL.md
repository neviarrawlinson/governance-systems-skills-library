---
name: ai-vendor-review
description: Reviews the AI-specific side of a vendor or an AI feature that an existing vendor adds, by checking what happens to your data, whether it trains models, who supplies the model underneath, whether accuracy and safety claims have proof, what a certificate really covers, how model changes are announced, and who pays when the output is wrong. Use when buying an AI product, when a current vendor switches on an AI feature, when reading AI terms, a model card, or a trust page, or when a vendor says "we don't train on your data", "NIST AI RMF certified", or "99% accurate".
---

# AI Vendor Review

## Purpose

Use this skill to decide whether a vendor's AI can be used with your data and for your purpose, on evidence and not on its trust page.

An ordinary vendor review asks whether the company is safe. It often misses four things that matter for AI: your data can become part of a model, the model may belong to someone else, the product can change overnight without a release, and nobody may answer for a wrong output.

This skill covers only the AI side. Use `third-party-risk-review` for the vendor as a whole, `vendor-contract-security-review` for wording, `soc-report-review` for a SOC report that a decision rests on, `privacy-impact-assessment` for personal data, `ai-risk-assessment` for a high-impact use, `ai-agent-access-review` for a product that acts in your systems, and `ai-testing-monitoring-review` for your own tests of it.

This skill does not give legal advice.

## Modes

- **New Vendor:** An AI product that you do not use yet.
- **New Feature:** A vendor in use adds or changes AI. The old approval does not cover it.

## Review Criteria

### Your Data
- What goes in: files, prompts, outputs, feedback, and data that the feature reads by itself?
- Does the contract, and not only the website, say whether any of it trains or improves a model? Does that include "de-identified" or "aggregated" data?
- How long is it kept, who can read it, and can you delete it? Can data come back out once a model has learned from it?
- Did your own customers allow this?

### The Model Underneath
- Whose model is it, where does it run, and is that company on the list of subprocessors?
- Do the terms of the model's supplier match what the vendor promises you?

### Claims
- What does each figure measure, who measured it, on which version, and on data like yours?
- What is the scope of each report or certificate? Does it name this feature?

### Change and Exit
- Will you be told before the model changes? Can you stay on a version, or test first?
- Can you switch the feature off, for everyone, by yourself? What happens to your data then?

### Control and Blame
- Can administrators limit who uses it, see what was done, and get the logs?
- Who pays if the output copies protected work, is wrong, or treats people unfairly? Are outputs left out of the promise?
- How fast must the vendor tell you about an AI incident?

## Decision Standards

- **Approve:** The contract protects your data, the model's supplier is known and covered, important claims have proof, and changes are announced.
- **Approve with Conditions:** Only Medium or Low gaps remain, and each has an owner and a date. A High gap is allowed only if you have already closed it yourself, for example with a setting that you control and have checked.
- **Hold:** A High or Critical gap is open, but terms, settings, or proof could close it.
- **Reject:** The gap is part of how the product works, or the vendor refuses to close it. Examples are a vendor that must train on your data, or a product built for a use that you may not have.

**Feature Status Now** is a separate answer: **Keep Off**, **Limited Use** (name the data and the people), **On**, or **Not Applicable** for a vendor that is not in use. While the decision is Hold, use Keep Off, or Limited Use with data that is not sensitive when the terms already allow it. If the feature is on or will switch itself on, turning it off is an action today.

Rate each gap Low, Medium, High, or Critical with the guide. Rate things as they stand now, before the steps that you recommend.

Switching a feature off may not be enough. New terms can cover all your content, also with the feature off. Check that, and say when the terms start. If they bind you anyway, say who decides whether to pause the whole service. A refusal counts only when it comes from someone who can speak for the vendor, not from a support chat.

### Claims

- **True in Part:** It is real but covers less than people think, such as a certificate for another office.
- **False:** The facts or the vendor's own terms contradict it.
- **Not Proven:** Nothing supports it, or the terms leave it open. "We never train on your data" is Not Proven when the terms allow use of de-identified data but do not mention training, and False when they mention it.

## Required Output Format

### AI Vendor Summary

Vendor and Product:  
Mode: New Vendor / New Feature  
Intended Use:  
Data Involved:  
Recommended Decision: Approve / Approve with Conditions / Hold / Reject  
Feature Status Now: Keep Off / Limited Use / On / Not Applicable  
Highest Gap: Low / Medium / High / Critical  
Primary Reason:

### Act Now

List steps for today or before a fixed date, each with an owner. Write "None" if there are none.

### Data Path

| Data | Who Receives It | Kept How Long | Used to Train or Improve? | Where It Says So |
|---|---|---|---|---|
|  |  |  |  |  |

Follow the data to the model's supplier. Write "Not provided" where nothing says.

### Claim Check

| Vendor's Claim | Proof Given | What It Really Shows | Result |
|---|---|---|---|
|  |  |  |  |

Use True, True in Part, False, or Not Proven.

### Gap Review

| Area | What the Facts Show | Rating | What Would Close It |
|---|---|---|---|
| Training on your data |  |  |  |
| Keeping and deleting |  |  |  |
| Model supplier |  |  |  |
| Reports and certificates |  |  |  |
| Accuracy and fairness |  |  |  |
| Model changes |  |  |  |
| Admin controls and logs |  |  |  |
| Outputs and who pays |  |  |  |
| Incident notice |  |  |  |
| Exit |  |  |  |
| Our own promises |  |  |  |

Write "None" under Rating when there is no gap, and "Not provided" when there are no facts. If the guide has a default for a contract that is silent, and you have the contract, use that default. If one row holds two facts, give the higher rating.

### Terms That Conflict

| Document | Says | Conflicts With | Which One Counts |
|---|---|---|---|
|  |  |  |  |

If you cannot tell which one counts, send it to counsel. Write "None" if there are none.

### Our Own Promises

List promises to your customers, staff, or insurer that this AI could break. Write "None found" and what you checked if there are none.

### Questions for the Vendor

Ask at most ten. Each one names the proof that would answer it.

### Actions

| Action | Gap It Closes | Owner | Due |
|---|---|---|---|
|  |  |  |  |

### Other Reviews Needed

| Skill | Why | Before Go-Live? |
|---|---|---|
|  |  |  |

### Missing Information

List only what could change the decision or a rating.

### Vendor Record Note

Write a concise note that can be pasted into the vendor record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- Put steps for today or before a fixed date under Act Now, and the rest under Actions. Do not repeat a step.
- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent terms, model names, reports, prices, or answers from the vendor.
- The signed contract counts more than a website, a sales email, or a trust page. If the contract is silent, the point is open.
- "We don't train on your data" and "we may use de-identified data to improve our services" can stand in the same set of documents. Read both, and name the conflict.
- A report or certificate covers its scope, its dates, and nothing else.
- A vendor that will not name its model supplier has not answered the question. Record it as a gap.
- Do not treat a famous model supplier as proof that the product is safe.
- A small supplier may have little paper. Rate what the gap could do to you, and offer a smaller use.
- Do not send your own test data, prompts, or customer names to the vendor in the questions.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before rating or judging a claim, read `references/ai-vendor-guide.md` for default ratings, what common claims prove, terms to ask for, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
