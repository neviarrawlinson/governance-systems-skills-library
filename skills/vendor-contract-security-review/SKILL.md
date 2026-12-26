---
name: vendor-contract-security-review
description: Reviews the security, privacy, audit, breach notice, subcontractor, AI, liability, and exit terms in a vendor contract, compares them with the data and duties involved, finds conflicts between documents, and proposes wording. Use when checking an MSA, SaaS terms, DPA, BAA, security addendum, or order form before signature or renewal, when asking whether a vendor's breach notice or audit clause is good enough, or when a vendor's email promise differs from the contract.
---

# Vendor Contract Security Review

## Purpose

Use this skill to find out whether the contract gives the organization the security and privacy rights it needs, in words it can enforce.

A good vendor can offer a bad contract, and a good contract does not make a vendor secure. Use `third-party-risk-review` to judge the vendor itself, and `vendor-monitoring-review` once the vendor is in use. Use `privacy-impact-assessment` for the use of personal data.

This skill does not give legal advice and does not review price or general commercial terms. It prepares counsel and procurement. Counsel approves the final wording.

## Review Criteria

### What Is at Stake
- What data, access, and service does the vendor have, and how critical is it?
- Which laws, customer contracts, and policies set terms that this contract must contain or match?

### Which Words Win
- Which documents make up the contract, and which one wins if they conflict?
- Can the vendor change terms by updating a web page?
- Is a promise from sales, a questionnaire, or a brochure part of the contract? An entire agreement clause usually shuts it out.

### Security
- Is there a specific duty, such as named controls or a standard? "Industry standard" and "commercially reasonable" are hard to enforce alone.
- Must the vendor keep a SOC 2 or ISO 27001 report current and share it?
- Has the vendor claimed a report or certificate without giving it? Ask for it, and say that judging it belongs to `third-party-risk-review`. A contract clause does not replace that review.

### Incident Notice
- What event triggers notice, and what starts the clock? "After confirmation" lets the vendor decide when the clock starts.
- Is the period short enough to meet your own deadlines to regulators and customers? Compare the hours.
- Must the vendor give facts, cooperate, and pay for notices?

### Data Use
- May the vendor use the data for its own purposes, such as analytics or AI training? Look at definitions such as "Usage Data" and "Aggregated Data".
- May the vendor remove identities from the data and keep the result? For HIPAA data, that step is itself a use, so the BAA must permit it. Ask for the method, and send the question to counsel.
- Where is the data, and may that change?

### Subcontractors
- Is there a list, notice of a change, a right to object, equal duties, and full vendor responsibility?

### Audit
- What can you see, how often, and after an incident? May your regulator look?

### Liability
- Does the cap cover a realistic breach? Compare it with the number of records.
- Are breach costs excluded as "indirect" loss? Which claims are outside the cap?

### Exit
- Can you leave for a security failure? How do you get the data, in what format, and for how long?
- When is data deleted, backups included, and will the vendor certify it?

## Decision Standards

- **Ready:** No Blocker remains, and each Negotiate item is agreed or accepted in writing by someone with authority.
- **Ready with Changes:** No Blocker remains, but at least one Negotiate item is still open.
- **Not Ready:** At least one Blocker remains.
- **Escalate:** The vendor refused to fix a Blocker, or the business wants to sign anyway. Someone with authority must decide.

Rate each term:

- **Blocker:** A term that the law or your own contract requires is missing or contradicted, or a term creates a serious exposure for this data. Do not sign until it is fixed.
  A serious exposure means that one failure could harm people or cost far more than you could recover, and no other term or control limits it.
- **Negotiate:** The term is weak, but the risk is limited or another term or control helps.
- **Acceptable:** It meets the need.
- **Not Needed:** It does not apply to this data and service. Give the reason.

Judge by need. A term that is a Blocker for health data can be Acceptable for a public event tool.

If the contract is already signed, use the same ratings. Then say what to fix now by amendment, what to raise at renewal, and which control helps until then.

## Required Output Format

### Contract Decision Summary

Vendor and Service:  
Documents Reviewed: List them, with version or date  
Documents Missing:  
Signature Status: Unsigned / Signed / Renewal / Not Provided  
Recommended Decision: Ready / Ready with Changes / Not Ready / Escalate  
Blockers: Number and topics  
Primary Reason:

### What the Contract Must Protect

State the data, the access, how critical the service is, and each outside duty that sets a term. Mark a law "may apply" when a fact is missing.

### Clause Review

| Topic | What It Says | Where | What Is Needed | Rating |
|---|---|---|---|---|
|  |  |  |  |  |

Quote only the few words that matter, and give the section. Write "Silent" when a topic is missing. List Blockers first.

### Conflicts Between Documents

| Topic | Version A | Version B | Which Wins | Effect |
|---|---|---|---|---|
|  |  |  |  |  |

Include promises made outside the contract. Write "None found" if there are none.

### Deadline Check

| Your Duty | Your Deadline | Vendor's Notice to You | Time Left |
|---|---|---|---|
|  |  |  |  |

Time Left is your deadline minus the vendor's notice. Write "None: late by" and the hours if it is negative, and "No fixed limit" if the clock has no fixed start.

### Proposed Wording

| Topic | Ask For | Fallback | Give Up Only If |
|---|---|---|---|
|  |  |  |  |

For a term that the law requires, write "Do not give up" in the last column. Give draft wording for each Blocker, and a short request for each Negotiate item. Counsel approves the wording.

### What You Promise the Vendor

List security or data duties that the contract puts on your organization, and whether you can meet them. Write "None found" if there are none.

### Questions for Counsel

Ask only the questions that would change a rating or the wording.

### Contract Review Note

Write a concise note that can be pasted into the vendor record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent clauses, section numbers, law, or what a missing document says. Ask for the document.
- Read definitions first. Most surprises are there.
- Do not state that a clause is unlawful or unenforceable. Say what it lacks and send it to counsel.
- When two documents conflict, use the version that is worse for your organization until the order of precedence is clear.
- An email promise counts only when it is in the signed contract. Turn it into wording.
- Group related Blockers into one ask, such as one change to the order of precedence. Count topics, not sentences.
- If you have only excerpts, write "Not in the text provided" instead of "Silent".
- Keep the asks few. Ten small requests can cost you the two that matter.
- Label recommended owners and dates as recommendations, not facts.
- Contracts are often confidential. Ask the user to confirm that they may share the text.

## Reference Files

- Before rating clauses, read `references/clause-guide.md` for strong and weak wording, fallbacks, and draft clauses.
- Before stating what a law or framework requires, read `references/required-terms.md`.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
