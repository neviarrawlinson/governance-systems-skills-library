---
name: encryption-key-management-review
description: Reviews how data is encrypted and how keys and certificates are managed, by asking which threat each layer of encryption stops, who can use or delete the keys, whether rotation, backup, and algorithms hold up, and whether a claim such as "everything is encrypted" is true. Use when someone claims encryption at rest or in transit, when reviewing a key management policy, KMS or HSM design, key rotation, FIPS validation, certificates, or post-quantum plans, or when a key may be exposed.
---

# Encryption and Key Management Review

## Purpose

Use this skill to decide whether encryption protects the data that it is meant to protect, and whether a claim about it is true.

Encryption moves the problem from the data to the key. Whoever can use the key can read the data, so the review follows the keys.

This skill reviews records and designs. It does not test systems or write cryptographic code. If a key and the data that it protects may both be exposed, say so first and recommend that `breach-notification-assessment` starts today, beside this review. Use `data-classification-retention-review` to set data levels, `cloud-security-configuration-review` for other cloud settings, `user-access-review` for a full access review, `policy-exception-review` for a system that cannot be encrypted yet, and `security-questionnaire-response` to answer a full questionnaire.

## Modes

- **Review:** Check current encryption, keys, certificates, or a claim about them.
- **Design:** Check a planned design or a policy before it is used.

## Review Criteria

### What Is Protected, and from What
- Which data needs protection, and where does it live: databases, files, backups, exports, logs, laptops, and links between systems?
- At which layer is it encrypted, and which threat does that stop? Disk encryption stops a stolen disk. It does not stop someone who is signed in.
- Which copies or links have no encryption?

### Who Can Use the Keys
- Who can use, change, or delete each key? Can the same people also read the data and change the logs?
- Is a key or its password stored next to the data, in code, or on one person's computer?

### Life Cycle
- Is there a list of keys, each with an owner, a purpose, and dates?
- Were keys rotated when due? What does rotation do to old data and old key versions?
- Can a key be recovered if it is lost? Can one person destroy it? How long is the wait before deletion?
- What happens when a key is exposed? Were exposed keys replaced?

### Strength
- Are the algorithms, key lengths, and protocol versions still approved?
- If a rule or a contract asks for FIPS validation, is there a certificate number for the module, version, and platform in use, and what is its status?

### Certificates
- Is every certificate known, owned, and renewed by a tool? Can renewal keep up as lifetimes get shorter?

### Later
- Which data must stay secret past 2035 and travels under public-key exchange that a quantum computer could break? Is there a list and a plan?

## Decision Standards

- **Adequate:** All sensitive data in scope is encrypted against the threats that matter, key use is separated from data access, no key is exposed, algorithms are approved, and critical keys can be recovered.
- **Adequate with Actions:** The main threats are covered. Only Medium and Low issues are open, or a High issue has a working control that covers it now. Each has an owner and a date.
- **Not Adequate:** Any one of these is true for sensitive data: a store, a backup, or a link that leaves a trusted network has no effective encryption. A key is exposed, or stored where a person who gets the data also gets the key. Protection depends on an algorithm that is no longer approved. Losing one person or one device would destroy the only key to data that must be kept.
- **Cannot Determine:** The data stores, the keys, or who can use them are unknown, and the facts at hand do not already show Not Adequate.

If no sensitive data is involved, say so, and use Adequate with Actions at most for weak spots.

In Design mode, use **Ready**, **Ready with Changes**, or **Not Ready**. Not Ready means that the design would be Not Adequate if it were built.

If the user has a claim to check, judge each part: **True**, **True in Part**, **False**, or **Not Proven**. The claim as a whole is only as good as its weakest part.

- **True:** the facts support every word.
- **True in Part:** the words are right for some data, but not for all of it. Name both. A part that says "all" or "every" and has a known exception cannot be sent, even if it is True in Part.
- Data whose key or password is exposed, or a link on a deprecated protocol, does not count as encrypted in a claim to someone outside.
- **False:** the facts contradict it for the main data or for most of the items.
- **Not Proven:** nothing contradicts it, and nothing supports it. A certificate on the historical list supports "used a module that was validated under FIPS 140-2, now historical", and not "FIPS-validated" alone.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Encryption Review Summary

Scope:  
Mode: Review / Design  
Sensitive Data:  
Recommended Decision:  
Can the Claim Be Made?: Yes / No / Not Applicable  
Primary Reason:

### Act Now

List any key that may be exposed, and any store or link that is open today, with the first step. Write "None" if there are none.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim.

### Data and Encryption

| Data Store or Link | Encryption and Layer | Stops | Does Not Stop | Result |
|---|---|---|---|---|
|  |  |  |  |  |

### Keys and Access

| Key or Group | Who Can Use, Change, or Delete It | Rotation | Recovery | Issue |
|---|---|---|---|---|
|  |  |  |  |  |

Show the arithmetic for any rotation figure.

### Algorithms, Modules, and Certificates

| Item | In Use | Status | Action |
|---|---|---|---|
|  |  |  |  |

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Long-Term Secrecy

State which data must stay secret past 2035, which public-key methods protect it, and the next step. Write "Not provided" if it is not known.

### Statement That Can Be Made Today

Write wording that the facts support, for the audience that asked. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change the decision or a rating.

### Encryption Record Note

Write a concise note that can be pasted into the system or audit record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent algorithms, key counts, dates, owners, certificate numbers, or settings.
- Never ask for, repeat, or store a key, a password, or a secret. If one appears in the input, do not copy it. Say that it was shared, and treat it as exposed.
- Removing a key from a file or a code repository does not undo the exposure. The key must be replaced, and use of it since the first exposure must be checked in the logs.
- Rotation alone does not protect old data. If an exposed key encrypted it, replace the key, encrypt the data again, and disable the old key.
- Do not disable or delete a key until you know what still needs it. Deleting the only key destroys the data, and may break a retention duty or a legal hold.
- "FIPS compliant" is a claim. "FIPS validated" needs a certificate number. An algorithm is approved, and a module is validated.
- A key service reduces risk only if few people can use the keys. Count the people and the services.
- Do not say that the law was met. Say what the facts show, and send legal questions to counsel.
- A quantum risk is real but is seldom the first problem. Rank it after exposed keys and missing encryption.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before judging layers, rotation, algorithms, or claims, read `references/encryption-guide.md` for threats, defaults, status dates, ratings, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
