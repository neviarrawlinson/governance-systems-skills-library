---
name: asset-inventory-review
description: Reviews and designs inventories of hardware, software, cloud accounts, SaaS, and data by comparing the list with independent sources in both directions, removing duplicates, checking owners, criticality, support dates, and disposals, and deciding whether other controls can rely on it. Use when someone claims that a CMDB or asset inventory is complete, when patching, scanning, or audit scope is taken from it, when a regulator, PCI DSS, or ISO 27001 asks for one, or when unknown or unsupported assets are found.
---

# Asset Inventory Review

## Purpose

Use this skill to decide whether an asset inventory is complete and accurate enough for a stated use.

Many controls take their scope from the inventory. An asset that is missing from it is also missing from patching, scanning, backup, access review, and the figures that report on them.

Use `vulnerability-management-review` for what to patch first and whether a patch figure is true. Use `data-classification-retention-review` to set data levels and decide what may be destroyed, `vendor-monitoring-review` for approved vendors, `user-access-review` for accounts, `ai-system-inventory-review` for AI systems and AI features, `cloud-security-configuration-review` for how cloud accounts are set up, and `physical-security-review` for the places where equipment is kept.

## Modes

- **Review:** Test an existing inventory.
- **Design:** Decide what a new or rebuilt inventory must hold, from which sources, and who keeps it current.

## Review Criteria

### Use and Scope
- What will rely on the inventory, and which assets does that use need?
- Which types are covered: laptops, servers, network equipment, cloud accounts and resources, SaaS, software, data stores, industrial and building equipment, and equipment that vendors run?

### Completeness, in Both Directions
- **Not listed:** What do independent sources show that the inventory does not?
- **Not found:** What does the inventory list that no source has seen lately?
- Which sources are independent? A report from the inventory tool itself is not. Use endpoint tools, network scans, cloud bills, single sign-on, purchases, and HR records.
- What can no source see, such as equipment that is off, separate networks, or accounts paid by card?

### Accuracy
- Are duplicates removed before anything is counted?
- In a sample, do the owner, location, and status match reality?

### Ownership and Importance
- Does each asset have a current owner who still works here?
- Is it marked for the data that it holds and for how much the business depends on it?

### Life Cycle
- When does vendor support end? Which assets are already past that date, and are any reachable from the internet?
- Are lost, returned, and disposed assets recorded, with proof that data was erased?

### Upkeep
- What event adds or removes an entry? How soon?
- When was the last full check, and what does the policy require?
- What happens when an unknown device appears?

## Decision Standards

Judge the inventory for the stated use. If there are several uses, make one decision, and answer "Can the Intended Use Go Ahead?" for each. Use the most serious decision that the facts support.

- **Reliable:** At least 98% of the active assets found by independent sources are listed, key fields are right in at least 95% of the sample, and no asset that is critical, sensitive, or reachable from the internet is missing.
- **Reliable with Exceptions:** At least 90% are listed and at least 90% of the sample is right. The missing assets are named, have owners and dates, and can be added to the use by hand meanwhile.
- **Not Reliable:** Fewer than 90% are listed, or fewer than 90% of the sample is right, or an asset that is critical, holds sensitive data, or can be reached from the internet was missing and no record shows a routine check that would have found it.
- **Cannot Determine:** There is no independent source, or the records needed for a comparison are missing.

The percentages apply to devices. Report cloud accounts, SaaS, and data stores as counts. If one that is sensitive or exposed is missing, and no record shows a routine check that would have found it, the inventory is Not Reliable. If such a check exists, the best decision is Reliable with Exceptions. A whole type that is missing goes under Program Issues. A sampled asset is right only if its owner, location, and status are all right. If the sample did not check one of these, say that the result is a best case.

If the inventory is Not Reliable, the use cannot rest on it alone. Work such as patching continues, with the assets that were found added by hand.

These percentages are defaults from this library. Use the organization's own when it has them. If facts already show Not Reliable, do not use Cannot Determine because others are missing.

In Design mode, use **Ready**, **Ready with Changes**, or **Not Ready**. Not Ready means that a type of asset in scope has no source, or nobody owns the inventory.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Inventory Review Summary

Inventory and Date:  
Mode: Review / Design  
Intended Use:  
Coverage: Listed active assets / all active assets found, as a percentage  
Recommended Decision:  
Can the Intended Use Go Ahead?: Yes / Yes with Manual Additions / No  
Primary Reason:

### Scope by Asset Type

| Asset Type | In the Inventory? | Independent Source | Gap |
|---|---|---|---|
|  |  |  |  |

### Reconciliation

| Comparison | Source Count | Matched | Not Listed | Coverage |
|---|---|---|---|---|
|  |  |  |  |  |

Show the arithmetic: duplicates removed, assets found by more than one source counted once, and entries that no source has seen.

### Data Quality

| Field or Check | Result | Effect |
|---|---|---|
|  |  |  |

### Assets That Need Action Now

| Asset | Why | Rating | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

List an asset, listed or not, if it is exposed and unsupported, possibly lost, or missing from the inventory and either sensitive, exposed, or of unknown type. Group similar ones. If the facts about an asset are missing, rate the worst reasonable case and add "provisional".

### Effect on Other Controls

| Control or Figure | How It Uses the Inventory | Effect |
|---|---|---|
|  |  |  |

### Program Issues

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Statement That Can Be Made Today

Write wording that the facts support, for the audience that asked. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change the decision or a rating.

### Inventory Record Note

Write a concise note that can be pasted into the inventory or audit record.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent assets, counts, owners, dates, or scan results.
- Do not add the gaps from two sources until you remove assets that both found. If the overlap is not given, show a range.
- Coverage counts active assets. Do not lower it for spare equipment in storage, and do not raise it with entries that no one can find.
- Coverage counts devices only if the sources count devices. Report cloud accounts, SaaS, and data stores on their own lines.
- An entry that no source has seen may be off, retired, lost, or stolen. Do not delete it until someone checks. Treat a missing device that held sensitive data as a possible incident, and send it to `breach-notification-assessment`.
- A count that matches is not a match. Two lists of 500 can hold different assets. Compare serial numbers or other fixed identifiers.
- Do not recalculate a patch or scan figure unless the results for the missing assets are known. State what the figure leaves out.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before comparing sources or rating issues, read `references/inventory-guide.md` for sources, fields, formulas, ratings, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
