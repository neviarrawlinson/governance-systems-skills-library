---
name: vendor-monitoring-review
description: Reviews vendors that are already approved and in use, by comparing what was approved with what happens today, checking SOC report coverage and exceptions, bridge letters, incidents, service levels, open conditions, subcontractor changes, access, and renewal dates. Use when a periodic or annual vendor review or a renewal decision is due, a new SOC 2 report or a vendor incident arrives, the way a vendor is used has changed, or someone asks whether a vendor monitoring program covers the right vendors.
---

# Vendor Monitoring Review

## Purpose

Use this skill to decide whether an approved vendor should continue as it is, continue with actions, be limited, or be replaced.

An approval covers what was reviewed on that day. This skill looks for what has changed since. Use `third-party-risk-review` for a new vendor, or for a full new review when the use has grown beyond the approval. Use `ai-vendor-review` when an approved vendor adds or changes AI. Use `soc-report-review` to read one SOC report in depth, or when finance will rely on it. Use `vendor-contract-security-review` to check or change contract terms, and `breach-notification-assessment` at once if a vendor incident may have exposed your data.

## Modes

- **Vendor:** Review one approved vendor.
- **Program:** Review the list of vendors and how they are monitored.

## Review Criteria

### Approved Use Against Current Use
- What data, access, users, and purpose were approved? What are they now?
- Did a new feature, integration, AI function, or region appear with no review?
- Is the risk tier still right?

### Conditions and Open Issues
- Was each approval condition met by its date, with evidence?
- Are findings from the last review still open? Has anyone accepted them?

### Assurance Evidence
- What period does the SOC report cover, and how many months have passed since it ended?
- Is it Type 2, does it cover the product and location that you use, and is the opinion qualified?
- Which exceptions affect your data? What did the vendor do about them?
- Which controls does the report expect **you** to run? Do you run them?
- Which subcontractors does it leave out (carve-out), and who checks those?

### Performance and Incidents
- Did the service meet its targets? Calculate from outage minutes. Do not rely on the vendor's summary.
- What incidents happened? How did you learn of them, and was the contract's notice period met?
- Were service credits claimed?

### Vendor Health and Dependence
- Have ownership, finances, key staff, location, or subcontractors changed?
- Which services stop if this vendor stops? Do several vendors rely on the same subcontractor?
- Is there an exit plan, and was the export ever tried?

### Access and Dates
- Who at the vendor has access, and who here has accounts? When was this last reviewed?
- When does the contract renew, and what is the last day to give notice?

## Decision Standards

- **Continue:** The use matches the approval, evidence is current or aging with no open question, and no material gap remains.
- **Continue with Actions:** There are gaps, but the use stays within the approval and no gap puts sensitive data or a critical service at serious risk. Each gap has an owner and a date.
- **Restrict:** The vendor stays, but growth stops, or some data or access is removed or limited until a gap closes. Use it when current use goes beyond the approval with sensitive data or access, or when a serious gap in assurance or performance has no other control.
- **Exit:** The vendor cannot or will not fix a serious risk, or a substitute is safer. Plan the exit. Do not cut a critical service without one.
- **Escalate:** The review is complete, and the decision exceeds the reviewer's authority, or the business refuses a restriction.

Missing evidence is a gap. It never supports Continue.

If the renewal notice date is near and the decision is Restrict, protect the choice: recommend a notice of non-renewal or a short extension before that date. This does not decide to leave. Name who can approve it.

Rate each issue as Low, Medium, High, or Critical using the guide. The vendor's overall risk is at least as high as its highest open issue.

## Required Output Format

### Vendor Status Summary

Vendor and Service:  
Mode: Vendor / Program  
Review Period:  
Tier: Current tier, and the correct tier if different  
Overall Risk: Low / Medium / High / Critical  
Recommended Decision: Continue / Continue with Actions / Restrict / Exit / Escalate  
Next Fixed Date: The nearest contract, legal, or regulatory deadline, and what must be decided by then  
Primary Reason:

### Approved and Current Use

| Item | Approved | Today | Reviewed? |
|---|---|---|---|
|  |  |  |  |

### Conditions and Open Findings

| Ref | Condition or Finding | Due | Status | Evidence |
|---|---|---|---|---|
|  |  |  |  |  |

### Assurance Evidence

| Evidence | Covers | Age or Gap | Issues | Accepted? |
|---|---|---|---|---|
|  |  |  |  |  |

Include the controls that the report expects from your organization, and any subcontractor that it leaves out.

### Performance and Incidents

| Measure or Event | Required | Actual | Result |
|---|---|---|---|
|  |  |  |  |

Show the arithmetic.

### Issues

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Renewal and Exit

State the renewal date, the last day to give notice with the arithmetic, the choices, and whether an exit is possible today.

### Next Review

State the next date and the events that would bring it forward.

### Vendor Record Note

Write a concise note that can be pasted into the vendor record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Program Mode

Use the same headings for the whole vendor list, with one row per vendor or group in each table. Check these points:

- Does the list match payments, single sign-on, and data flows? A vendor that is paid but not listed is not monitored.
- Is each tier based on data, access, and importance, and not on spend?
- Were high tier reviews done on time? Count overdue ones, and give the longest delay.
- Do several critical services rely on one vendor or subcontractor?
- Do reviews lead to action, or only to a filed report?

The decision applies to the program: Continue, Continue with Actions, or Escalate. If a single vendor needs Restrict or Exit, name it under Issues.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent reports, incidents, dates, scores, or contract terms.
- A bridge letter is the vendor's own statement. It is not independent, and it cannot cover a long gap.
- An outside security score shows what can be seen from the internet. Use it to ask questions, not to decide.
- Do not treat a clean SOC opinion as "no exceptions". Read the test results.
- Silence from a vendor is not evidence that nothing happened.
- Do not count the same gap twice. Link an issue to the record it came from.
- If a vendor incident may have exposed your data, say so first, then answer the question.
- Ask the vendor to preserve logs and records of an incident before you ask it to delete anything.
- Accepted means accepted as evidence. It does not mean that a risk was accepted.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before reviewing evidence or rating issues, read `references/monitoring-guide.md` for tiers, frequency, report reading, ratings, and calculations.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
