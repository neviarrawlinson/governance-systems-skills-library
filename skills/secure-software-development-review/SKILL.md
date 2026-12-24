---
name: secure-software-development-review
description: Reviews whether software that you build is safe to release and whether secure development practices really happen, by checking code review, security testing, open source parts, secrets, the build and signing process, test data, and AI-written code against records. Use when deciding on a release with open security findings, reviewing a software development policy or pipeline, answering a customer about SSDF, SBOM, or secure coding, or when someone says that all code is reviewed, scanned, or free of known vulnerabilities.
---

# Secure Software Development Review

## Purpose

Use this skill to decide whether a release can go out, and whether a claim about how you build software is true.

A policy says that code is reviewed. The merge records say whether it was. Trust the records.

This skill reviews records and results. It does not scan code, write exploits, or test systems. Use `vulnerability-management-review` for patches on systems that are running, `change-governance-review` for the deployment plan and approval, and `third-party-risk-review` for software that you buy. Use `encryption-key-management-review` for signing keys in depth, `breach-notification-assessment` if a weakness or a secret may already have been used to reach data, `ai-governance-intake-review` for approving an AI coding tool, and `security-questionnaire-response` for a full questionnaire.

## Modes

- **Release:** Decide whether one version can go out.
- **Practice:** Decide whether the development process works, or whether a claim about it is true.

If the request covers both, run both, and show the release decision first.

## Review Criteria

### Design
- What changed, and does the change touch sign-in, payment, personal data, file uploads, or anything open to the internet?
- Did someone ask what could go wrong before the code was written?

### Code Review
- Of all merges in the period, how many had approval from a second person who did not write the code? Count bots, administrators, and emergency merges.
- Can anyone bypass the rule? Who did, and why?
- Who is accountable for code that an AI tool wrote?

### Testing
- Which checks ran: code scan, open source scan, secret scan, running application test, penetration test? On this version, or on an older one?
- Does a failed check stop the release, or only warn?
- For each serious finding: is it real, can it be reached, and is it in the shipped product?

### Open Source and Suppliers
- Are versions fixed, or does the build take the latest?
- Is there a list of parts (SBOM) for this version? Does it match what ships?

### Secrets, Build, and Signing
- Are secrets in the code or its history? Were they replaced?
- Who can change the build? Is the release built and signed by the pipeline, or on one person's computer?

### Environments and Data
- Is real customer data used in testing? Can the same person write code and release it alone?

### After Release
- How do outsiders report a weakness, who responds, and how fast can a fix go out?

## Decision Standards

### Release

- **Ship:** No confirmed Critical or High issue is open in what ships, required checks ran on this version, and the release can be traced to reviewed code.
- **Ship with Conditions:** Only Medium and Low issues are open. Or a High issue has a control that was tested and stops it on this version, a fix date, and written acceptance by someone with authority who is not on the delivery team.
- **Do Not Ship:** A confirmed Critical issue is in what ships. Or a High issue has no working control or no authorized acceptance. Or the release cannot be traced to its code, or an exposed secret still works and may open the systems that run or build it.
- **Cannot Determine:** Required checks did not run on this version, and no fact shows Do Not Ship.

A weak practice blocks a release only when it touches this version: merges in it that nobody approved, parts that were not fixed and scanned, or a build that nobody can trace. If you do not know whether it touches this version, it blocks until someone checks. A weak practice that does not touch this version does not block it, even if it rates High. A check on this version can lift the block. Repairing the practice for good is a separate action.

**Urgent fix for a live weakness:** do not hold it for the blocks above. Keep the change small, have a second person approve it, test the fix, record the commit and who built it, and get written approval from someone outside the delivery team. Review it fully within days.

A deadline is not a control. If one feature holds the problem, say whether the rest could ship without it, and what must be tested again.

### Practice

- **Working:** The records show that each required step happened for at least 95% of changes, exceptions were approved, and failed checks stop a release.
- **Working with Gaps:** The steps exist and mostly happen, and each gap has an owner and a date.
- **Not Working:** A key step can be skipped without anyone knowing, a failed check does not stop anything, or the people who write code can release it alone without a record.
- **Cannot Determine:** There are no records to check.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. A part that says "all", "every", or "no" and has a known exception cannot be sent. For "we follow" a framework, use True in Part if the records show some practices and not others, and False if key practices are missing by choice or were never started. Neither can be sent as written. "No known vulnerabilities" is true only for a named version, on a named date, after named scans.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Software Review Summary

Product and Version:  
Mode: Release / Practice / Both  
Release Decision: Use the terms in Decision Standards, or Not Applicable  
Practice Decision: Use the terms in Decision Standards, or Not Applicable  
Can the Claim Be Made?: Yes / No / Not Applicable  
Primary Reason:

### Act Now

List any exposed secret, any weakness that is already live, and any real customer data in the wrong place, with the first step. Write "None" if there are none.

### Release Blockers

| Finding | In What Ships? | Reachable? | Confirmed By | Rating | What Lifts the Block |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Write "None" if nothing blocks. Findings that look serious but do not block go here too, with the reason. For a weak practice, write "Not applicable" under Reachable.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim.

### Code Review Coverage

| Group | Merges | Approved by a Second Person | Not Approved |
|---|---|---|---|
|  |  |  |  |

Show the arithmetic.

### Practices

| Practice | What the Records Show | Result | Gap |
|---|---|---|---|
|  |  |  |  |

Result is Met, Partly Met, Not Met, or Not Known. Cover design, review, testing, open source parts, secrets, build and signing, test data, and response to reports.

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Rules That May Apply

| Rule or Request | Why It May Apply | What to Check |
|---|---|---|
|  |  |  |

### Statement That Can Be Made Today

Write wording that the facts support. If a serious weakness is live and customers do not know, do not hint that all is well, and send the question of telling them to counsel. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change a decision or a rating.

### Release Record Note

Write a concise note that can be pasted into the release or change record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent findings, versions, counts, approvals, scan results, or dates.
- Never ask for, repeat, or store a secret. If one appears in the input, do not copy it. Treat it as exposed.
- Removing a secret from the code does not remove it from the history. It must be replaced, and its use since the first exposure must be checked.
- Do not write an exploit or step-by-step attack instructions. Describe the weakness, its effect, and the fix.
- A scanner's rating is a start. Rate by whether the weakness ships, whether it can be reached, and what it opens. Record who decided that a finding is false.
- If a weakness is also in the version that customers run today, holding the new release does not protect them. Say so, and ask for a fix to the live version.
- A penetration test of an older version says little about new features.
- A list of parts is not a security test. It lets you answer quickly when a part turns out to be weak.
- Code that an AI tool wrote needs the same review by a person as any other code. An AI review does not count as the second person.
- "We follow SSDF" is a claim about practices. SSDF has no certificate.
- Do not say that a law applies or was met. Say what the facts show, and send legal questions to counsel.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before judging a finding, a practice, or a claim, read `references/secure-development-guide.md` for practices, ratings, metrics, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
