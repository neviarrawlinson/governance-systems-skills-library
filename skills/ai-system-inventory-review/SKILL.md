---
name: ai-system-inventory-review
description: Builds and checks a list of every AI system, model, agent, and AI feature an organization uses or sells, finds AI that is missing from the list, gives each use a tier, and flags which laws may apply, such as EU AI Act prohibited, high-risk, or transparency rules and US state laws on automated decisions. Use when building or reviewing an AI inventory or AI register, classifying AI systems under the EU AI Act, looking for shadow AI, preparing for ISO/IEC 42001, or when someone says "we have a complete AI inventory", "we don't use AI", or "none of our AI is high-risk".
---

# AI System Inventory Review

## Purpose

Use this skill to decide whether the organization knows what AI it uses, and which uses need a closer look first.

AI arrives in three ways: someone buys it, someone builds it, or a product that is already in use switches it on. A list made from purchase requests sees only the first.

This skill sorts uses into tiers. It does not approve them. Use `ai-governance-intake-review` for one new request, `ai-risk-assessment` for a use in the top tiers, `ai-vendor-review` for an AI supplier or a new AI feature, `ai-agent-access-review` for what an agent can reach, and `asset-inventory-review` for hardware, software, and other assets.

This skill does not give legal advice. It names rules that may apply, and the fact that decides it. Counsel makes the legal classification.

## Modes

- **Build:** Make the list from facts and records.
- **Review:** Check a list, a classification, or a claim about them.

If the user does not say which, use Review when a list or a claim is provided. Otherwise use Build.

## Review Criteria

### Completeness
- Which sources were compared with the list: sign-in records, expenses, purchase records, code and model access keys, browser and network records, vendor release notes, and a question to each team?
- Is AI inside existing products on the list? Is AI that staff use with a private account on it?
- Does the list hold duplicates, retired systems, or one row for a tool with several uses?

### Each Record
- What does the system decide, recommend, create, or do? For whom?
- Who owns it by name or role? Which model or vendor is behind it?
- Where are the people it affects? Which data goes in? Can it act alone?
- Is the organization the one that builds it, changes it, sells it under its own name, or only uses it?

### Classification
- Does the use, and not the product name, decide the tier?
- Who made the classification, from which facts, and is it written down?
- Does a "not high-risk" answer rest on what the vendor says, or on what the system does here?

### Staying Current
- What adds a record: a purchase, a new feature, a new use, a new country?
- When was each record last checked, and what makes it due again?

## Decision Standards

Judge the list for the use in question, such as a customer statement or a regulator's request.

- **Reliable:** At least three independent sources were compared, no use in the Stop or High tier is missing or wrongly placed, at least 95% of known systems are listed, and each record has an owner.
- **Reliable with Corrections:** The gaps are known, none is in the Stop or High tier, and each has an owner and a date.
- **Not Reliable:** A use in the Stop or High tier is missing or wrongly placed, or fewer than 80% of known systems are listed. With 10 or fewer known systems, one missing Low use does not count toward this 80%.
- **Cannot Determine:** Nobody has compared the list with another source, and no fact shows Not Reliable.

Between 80% and 95%, use Reliable with Corrections when no missing use is in the top two tiers. If nothing at all is known about the use of a missing system, treat it as High until someone finds out.

The source that the list was made from counts as one source. Release notes and settings of all vendors together count as one, and only when the important vendors were read. A new AI feature in a listed system does not change the coverage figure, but it is a missing use.

For a list that you build, use the same words for the draft. A list built from one person's answers is Cannot Determine.

**Stop Today?** is a separate answer: **Yes** for a use that may be prohibited where it is used, **Check Today** when one missing fact decides that, or when a use in the High tier may need a step first under a rule in force, such as a bias audit, and nobody knows if it was done, or **No**. Other duties go under Legal Flags. A use in the High tier that has no risk assessment does not stop for that reason alone. Recommend a pause if nobody has ever reviewed it. A stop is a pause while counsel looks. It is not a finding that a law was broken.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. "None of our AI is high-risk" is Not Proven when the legal check was not done, and False when the facts put a use in the High tier of this library. When it is a legal claim, add that counsel decides the legal class.

## Required Output Format

### AI Inventory Summary

Scope:  
Mode: Build / Review  
Recommended Decision: Reliable / Reliable with Corrections / Not Reliable / Cannot Determine  
Systems Listed: rows, and real systems after duplicates and retired ones are removed  
Systems Known in Total:  
Coverage: listed / known, as a percentage  
Stop Today?: Yes / Check Today / No  
Primary Reason:

### Stop or Check Today

For each such use, give the use, why, who pauses it, what to save first, and who decides on a restart. Write "None" if there are none.

### Coverage Check

| Source | What It Shows | Not on the List | Checked? |
|---|---|---|---|
|  |  |  |  |

Add a row for each important source that nobody looked at.

### AI Register

| Ref | System and Use | Owner | Our Role | People Affected, and Where | Acts Alone? | Tier | Listed As |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

Use one row for each use. Put the highest tier first. Write "Not listed" under Listed As when it was missing. Put retired systems last, marked Retired, with no tier.

### Classification Changes

| Use | Was | Should Be | Fact That Decides It |
|---|---|---|---|
|  |  |  |  |

### Legal Flags for Counsel

| Use | Place and Rule | May Apply Because | Fact Still Needed | Date to Watch |
|---|---|---|---|---|
|  |  |  |  |  |

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim. If a statement is needed now, end with wording that the facts support.

### Next Reviews

| Use | Skill | Why | By When |
|---|---|---|---|
|  |  |  |  |

### Actions

| Action | Owner | Due |
|---|---|---|
|  |  |  |

Include who adds or reopens a record when something is bought, added, or changed. Name who sets each tier from now on. The buyer of a tool should not set it alone.

### Missing Information

List only what could change a tier, a legal flag, or the decision.

### Register Record Note

Write a concise note that can be pasted into the AI register or the governance record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent systems, owners, vendors, users, places, or dates.
- Count systems once. Show the arithmetic for coverage. The total is what is known, and the real number may be higher.
- Coverage counts systems. The register lists uses. Say so when the two numbers differ.
- A tier in this library is not a legal class. Keep the two apart in every table.
- Do not say that a law applies or was broken. Write "may apply".
- A vendor's statement that its product is not high-risk speaks for its intended purpose. The organization's own use can differ.
- Do not punish staff for telling you about AI they use. A list depends on honest answers. Offer a safe tool in place of a banned one.
- Do not ask for real prompts, personal data, or keys.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before giving a tier or naming a law, read `references/ai-classification-guide.md` for the tiers, the record fields, the sources, and the current legal dates.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
