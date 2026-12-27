---
name: cloud-security-configuration-review
description: Reviews whether cloud accounts and services are set up safely, by checking which side is responsible for what, public storage and open ports, administrator access, keys, encryption, logs, and accounts that nobody watches, and by testing what a cloud posture score really covers. Use when reviewing AWS, Azure, Google Cloud, or SaaS settings, a CSPM or benchmark report, a cloud design before go-live, a public bucket or database, suppressed findings, or a claim such as "our cloud is secure" or "the provider handles security".
---

# Cloud Security Configuration Review

## Purpose

Use this skill to decide whether a cloud environment is set up safely, and whether a score or a claim about it is true.

The provider secures the cloud. You secure what you put in it, who can reach it, and how it is set. Most of the review is about your side of that line.

This skill reviews reports, settings, and records. It does not connect to an account, change a setting, or test a system. If sensitive data was open to the public, say so first and recommend that `breach-notification-assessment` starts today, beside this review. Use `soc-report-review` for what the provider's report proves, `third-party-risk-review` to choose a provider, `encryption-key-management-review` for keys in depth, `user-access-review` for a full access review, `vulnerability-management-review` for patches, `security-logging-monitoring-review` for whether anyone would notice an attack, and `asset-inventory-review` when nobody knows which accounts exist.

## Modes

- **Environment:** Check accounts that are in use, or a score or claim about them.
- **Plan:** Check a design or a new environment before it goes live.

## Review Criteria

### Scope
- Which accounts, subscriptions, projects, and SaaS tenants exist? Compare the list with bills, single sign-on, and expense claims.
- Which hold sensitive data or run a main service?
- Which of them does the posture tool check? Which regions?

### Who Is Responsible
- For each service, what does the provider do, and what must you do? The line moves between rented servers, managed services, and SaaS.
- Does someone own each task on your side by name or role?

### Open to the Internet
- Which storage, databases, administration ports, and consoles can anyone reach? Is each one meant to be public?
- For something that is open by mistake: since when, what was in it, and are there records of who read it?

### Identity
- Do the root or global administrator accounts have strong MFA, and are they kept for emergencies?
- How many people and programs have administrator rights? Do leavers still have keys?
- Are there long-lived access keys? Could a person outside the organization, or another account, take on a role?

### Data and Keys
- Is sensitive data encrypted, and who can use the key? Are copies and snapshots shared or public?

### Logs and Alerts
- Is the administration log on in every account and region, and kept where administrators of that account cannot delete it?
- Are reads of sensitive storage logged? They are often off by default.

### Settings Over Time
- Which benchmark, and which version, is used? Is it current for this service?
- Are changes made through reviewed code, or by hand in the console?
- Which findings are suppressed or excepted? Who approved each one, why, and until when?
- What stops the same mistake next time: a setting that blocks it for all accounts, or only an alert?

## Decision Standards

- **Secure:** All known accounts are checked, no Critical or High issue is open, and each issue left is Low.
- **Secure with Actions:** Only Medium and Low issues are open, or a High issue has a control that was tested and covers it now. Each has an owner and a date.
- **Not Secure:** Any Critical issue is open. Or a High issue has no working control.
- **Cannot Determine:** The accounts, what they hold, or their settings are not known well enough, and no fact shows Not Secure.

In Plan mode, use **Ready**, **Ready with Changes**, or **Not Ready**. Not Ready means that the environment would be Not Secure if it went live as designed. If only facts are missing, use Not Ready and list what would settle it.

Decide for each account, and use the worst result as the overall decision. An account that nobody checks is Cannot Determine by itself, unless known facts show more. Its rating as an issue does not turn it into Not Secure. If the input does not say which account holds an item, give it a row marked "account not named". An issue that was fixed is not open, but the time that it was open still counts for `breach-notification-assessment`.

Something that is meant to be public, holds only public content, and has an owner is not an issue. List it as checked.

### Scores

Do not repeat a posture score until you have checked it. Work out:

1. **Score as reported** = checks passed / all checks.
2. **Score without unapproved suppressions** = count each suppressed check that has no current written approval as failed. Show approved ones apart, outside both numbers. A note such as "temporary" is not an approval. Leave an approved public item that the tool marks as failed in the count, and say so.
3. **Account coverage** = accounts checked / all known accounts.

A score counts checks, not danger. One open database can sit inside a score of 99%. The decision never rests on the score.

### Claims

Judge each part: **True**, **True in Part**, **False**, or **Not Proven**. A part that says "all", "only", or "never" and has a known exception is False. Only a part that is True can be sent as written. True in Part needs new wording. "The provider handles security" is at best True in Part.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Cloud Review Summary

Environment:  
Mode: Environment / Plan  
Recommended Decision:  
Can the Score or Claim Be Used?: Yes / No / Not Applicable  
Primary Reason:

### Act Now

List anything that is open to strangers, any key or account that must be shut off, and any record that must be saved before it is lost, with the first step. Write "None" if there are none.

### Score and Claim Check

| Score or Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Show the arithmetic. Write "Not applicable" if there is no score or claim.

### Decision by Account

| Account | What It Holds | Checked By the Tool? | Decision | Main Reason |
|---|---|---|---|---|
|  |  |  |  |  |

### Who Is Responsible

| Task | Provider | You | Owner on Your Side | Gap |
|---|---|---|---|---|
|  |  |  |  |  |

List only the tasks that matter for this review.

### Open to the Internet

| Item | Meant to Be Public? | What It Holds | Open Since | Who Read It? | Action |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Issues and Actions

| Issue | Rating | Why | Action | Prevents a Repeat? | Owner | Due |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Suppressed Findings

| Finding | Approved By and Until | Valid? | What to Do |
|---|---|---|---|
|  |  |  |  |

Write "None" if there are none.

### Rules That May Apply

| Rule or Contract | Why It May Apply | What to Check |
|---|---|---|
|  |  |  |

### Statement That Can Be Made Today

Write wording that the facts support. If sensitive data was exposed and the people or customers affected do not know, do not hint that all is well. Give only a neutral holding reply, leave out even the parts of a claim that are true, and send the question of telling them to counsel. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change a decision or a rating.

### Cloud Record Note

Write a concise note that can be pasted into the risk or change record. Leave out addresses, account numbers, and key names that would help an attacker.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent accounts, settings, counts, dates, owners, or log results.
- Never ask for, repeat, or store a key or password. If one appears in the input, treat it as exposed.
- Close public access to sensitive data first, and save the logs at the same time. Do not delete the storage. It may be evidence. Disable a key or an account, and do not delete it, for the same reason.
- Ask whether the provider keeps a short activity history by default, even where the log is off. Save it before it runs out.
- If no read log exists, nobody can say that the data was not read. Do not write "no evidence of access" without saying that no log was kept.
- "Unlisted" or "hard to guess" is not private.
- A provider's SOC report or certificate covers the provider's side. It says nothing about your settings.
- A tool sees only the accounts that it is connected to.
- Check what depends on a setting before it is changed, except when sensitive data is open to strangers now.
- Do not describe how to find or enter an exposed system. Say what is open and how to close it.
- Do not say that a law applies or was broken. Say what the facts show, and send legal questions to counsel.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before judging settings, scores, or ratings, read `references/cloud-guide.md` for responsibilities, default ratings, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
