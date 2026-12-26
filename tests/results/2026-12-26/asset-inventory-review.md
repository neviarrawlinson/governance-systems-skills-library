**No. Do not tell the regulator that the inventory is "100% complete and reviewed": it lists about 89% of the active devices found, and its last full review was in May 2025, before the filing year began. Patching should continue, but not from the inventory alone. Add the 143 unlisted devices and the 3 missing cloud accounts by hand.**

## Inventory Review Summary

**Inventory and Date:** Quillhaven Mutual device inventory, export of February 8, 2027. Reviewed February 10, 2027.  
**Mode:** Review  
**Intended Use:** (1) Support for the New York filing due April 15, 2027, for calendar year 2026. (2) Scope for patching.  
**Coverage:** 1,138 listed active devices / 1,281 active devices found = **88.8%** (estimate and upper limit)  
**Recommended Decision:** **Not Reliable**  
**Can the Intended Use Go Ahead?:**
- Regulator statement as worded: **No**
- Patching scope: **Yes with Manual Additions**

**Primary Reason:** Each of these is enough for Not Reliable:
1. Coverage is below 90%.
2. At most 82.5% of the sample was right, also below 90%.
3. A cloud account with a public page that takes policyholder claim documents is missing, and no record provided shows a routine check that would have found it.

The percentage limits are the review library's defaults, not regulatory limits. No Quillhaven targets were provided.

## Scope by Asset Type

| Asset Type | In the Inventory? | Independent Source | Gap |
|---|---|---|---|
| Devices (types not broken down) | Yes, 1,209 unique entries | Endpoint tool, network scan | 143 active devices not listed; 49 entries that need to be traced |
| VPN gateway | Yes | Not stated | Listed, but unsupported since October 31, 2026 |
| Cloud accounts | Partly, 11 of 14 | Provider's bill | 3 missing, one public and sensitive. Accounts with other providers, or paid by card, would not show on this bill |
| SaaS applications | No | None provided. Use single sign-on and expense records | Whole type missing |
| Software, data stores, vendor-run equipment, building equipment | Not stated | None provided | Unknown |

## Reconciliation

| Comparison | Source Count | Matched | Not Listed | Coverage |
|---|---|---|---|---|
| Endpoint tool, last 30 days | 1,118 | 1,031 | 87 | 92.2% |
| Network scan, February 6 | 1,206 | 1,098 | 108 | 91.0% |
| **Both, overlap removed** | **1,281** | **1,138** | **143** | **88.8%** |
| Cloud accounts (count only) | 14 | 11 | 3 | Not in the device figure |

**Arithmetic**

1. Unique entries: 1,240 − 31 repeats = **1,209**
2. Not listed: 87 + 108 − 52 found by both = **143** (35 endpoint only, 56 scan only, 52 both)
3. Listed and active: 1,209 − 71 not seen in 90 days = **1,138**
4. All active devices found: 1,138 + 143 = **1,281**
5. Coverage: 1,138 / 1,281 = **88.8%**

**Entries that no source has seen in 90 days (71):** 22 are spares confirmed in the store room, 9 are laptops last assigned to people who left, and 40 have no explanation. The 22 spares do not count against coverage.

**How firm is the figure?** The sources cover different periods (30 days, one day, and 90 days), so it is an estimate. Devices that neither tool can see are not in it. Even if all 71 unseen entries counted as active, coverage would be 1,209 / 1,352 = 89.4%, still below 90%.

Each tool alone shows more than 90%. The result falls below 90% only when their separate gaps are combined, so do not quote either tool's figure alone.

## Data Quality

| Field or Check | Result | Effect |
|---|---|---|
| Duplicates | 31 of 1,240 entries (2.5%) | The raw total overstates the inventory |
| Owner blank or outdated | 286 + 61 = 347 of 1,240 entries (28.0%) | No current person to approve patches, replacement, or disposal |
| Hand-checked sample | 7 of 40 wrong (17.5%), so at most 82.5% right | Below 90%. This is a best case: the result covers owner and location, and does not say that status was checked |
| Support end date | No field | Cannot show what is unsupported. 23 NYCRR 500.13(a) calls for it |
| Recovery time objective | No field | Cannot support recovery order. 500.13(a) calls for it |
| Classification or sensitivity | Not stated | 500.13(a) calls for it. Confirm that the field exists and is filled |
| Last full review | May 2025. Policy is quarterly | About 21 months ago. No full review took place in calendar year 2026 |

If the 347 owner entries were counted after removing duplicates, the rate would be 28.7%.

## Assets That Need Action Now

Owners and dates below are recommendations.

| Asset | Why | Rating | Action | Owner | Due |
|---|---|---|---|---|---|
| Missing cloud account with the public claims upload page | Holds or receives policyholder claim documents, is open to the internet, and is outside the inventory | High | Name an owner. Check who has access, whether stored files are public, logging, and patching. Add it to the inventory. If there are signs of unauthorized access, start incident response | Head of Cloud, with the CISO | Feb 12, 2027 |
| VPN gateway | Reachable from the internet, with vendor support over for more than three months. New flaws may never be fixed | High | Check for signs of compromise. Take it off the internet, or replace it. If it must stay for now, use `policy-exception-review`, with an end date and extra protection | Head of Network, with the CISO | Compromise check and decision Feb 12; replaced or offline by Mar 12, 2027 |
| 2 other missing cloud accounts | Contents and exposure unknown | High (provisional) | Find the owner, data, and public access. Add both | Head of Cloud | Feb 17, 2027 |
| 143 unlisted active devices | Type, owner, data, and exposure unknown. Some may not be company devices | High (provisional) | Identify each one, starting with the 56 seen only by the scan, which may have no endpoint tool. Add company devices to the inventory and patching. Block or remove the rest | Head of IT Operations | Plan for all by Feb 19; closed by Mar 5, 2027 |
| 9 laptops last assigned to people who left | Possibly lost or never returned, and may hold policyholder data | High (provisional) | Check return records, encryption, and last use. Lock or wipe remotely where possible, but first keep the records needed for an investigation | IT Asset Manager, with HR | Feb 17, 2027 |
| 40 unseen entries with no explanation | May be off, retired, lost, or stolen | High (provisional) | Trace each one, and find proof of disposal for any that were retired | IT Asset Manager | Feb 24, 2027 |

Do not delete any of the 49 untraced entries until someone checks them. Send any missing device that held sensitive data to `breach-notification-assessment` as soon as that is known. Regulatory notice periods can be short.

## Effect on Other Controls

| Control or Figure | How It Uses the Inventory | Effect |
|---|---|---|
| "99% of inventoried devices are patched" | The inventory is the total | It leaves out the 143 unlisted devices, and it says nothing about the 3 missing cloud accounts or SaaS. The report does not say how it treats duplicates or the 71 unseen entries. The true rate cannot be worked out until those devices are checked |
| VPN gateway in the patching report | Listed, so it may be in the 99% | It could count as "patched" only because the vendor no longer issues patches. Report it separately as unsupported |
| Patching scope | List of what to patch | Unlisted devices can be missed with no alert |
| Vulnerability scans, backup, and access review | Scope source not stated | If they use this list, they have the same gaps. Confirm |
| New York annual filing | Evidence for 500.13(a) | It does not support "100% complete and reviewed" |

Until the gaps are closed, report patching this way: "99% of inventoried devices are patched. This excludes 143 active devices that were not in the inventory, whose patch status is being checked." Use `vulnerability-management-review` to test the 99% itself.

## Program Issues

Owners and dates below are recommendations.

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| Proposed statement to the regulator | High | The facts contradict both "100% complete" and "reviewed" | Withdraw the wording. Have counsel advise on the form of the filing | CISO and General Counsel | Withdraw Feb 12; counsel's view by Mar 12, 2027 |
| SaaS is not inventoried | High (provisional) | An insurer's SaaS may hold policyholder data. Nobody can show which applications do | Build a list from single sign-on and expense records, with owner and data level | CISO, with Finance | Mar 19, 2027 |
| No routine cloud account check shown | High | A public, sensitive account was missed | Compare the provider's organization list and bill with the inventory each month | Head of Cloud | First check by Feb 26, 2027 |
| Quarterly review missed | Medium | Last done in May 2025. The policy was not followed at any point in 2026 | Complete a full comparison, then repeat it every quarter with a signed record | IT Asset Manager | Mar 26, 2027 |
| No support end date or recovery time objective field | Medium | 500.13(a) calls for tracking both | Add the fields. Fill critical and internet-facing assets first | IT Asset Manager, with system owners | Fields Feb 26; priority assets Mar 26, 2027 |
| 347 entries with no current owner | Medium | No one is accountable for action | Assign owners. Make reassignment part of the leaver process | IT Asset Manager, with HR | Mar 26, 2027 |
| Duplicates and wrong entries | Medium | They distort patching and coverage figures | Merge the 31 repeats, fix the 7 sample errors, and test a new sample that includes status | IT Asset Manager | Mar 5, 2027 |

## Statement That Can Be Made Today

**What the filing asks.** Under 23 NYCRR 500.17(b), the company either certifies that it materially complied during calendar year 2026, or acknowledges in writing what it did not meet. It is not a statement that an inventory is "100% complete". The highest-ranking executive and the CISO sign it.

**What this means for Quillhaven.** The inventory requirement took effect on November 1, 2025, so it applied throughout 2026. The missed reviews and missing fields weigh against certifying compliance with 500.13(a). Work finished before April 15 helps show progress, but does not change what was true in 2026. Counsel should decide with the signers whether the company can certify or must file the acknowledgment. That decision covers all of Part 500, not only the inventory.

**Do not use:** "Our inventory is 100% complete and reviewed."

**Draft wording for counsel to review:**

> Quillhaven Mutual maintains a device inventory. A comparison in February 2027 with two independent sources found that it listed an estimated 89% of the active devices detected. The last full review was completed in May 2025, and the quarterly reviews required by company policy were not completed in 2026. The inventory does not currently track support expiration dates or recovery time objectives. It did not include three cloud accounts or the company's SaaS applications. The company is correcting these gaps under a plan with named owners and dates.

Use the last sentence only after the plan is approved. The VPN gateway and any lost devices are not in this draft, so counsel should decide how to address them.

**For the CIO to use internally today:**

> The inventory covers about 89% of the active devices we can detect. It is not complete, and its last full review was in May 2025. We are adding the missing devices and cloud accounts to patching by hand.

## Missing Information

- **Signs of compromise or data exposure** on the VPN gateway or the claims upload account. Either could raise a rating to Critical.
- **What the 143 devices are,** and whether any are exposed or hold sensitive data. This could confirm or lower their provisional rating.
- **Data and encryption** on the 9 laptops and the 40 unexplained entries. Confirmed loss of sensitive data would be Critical.
- **Contents of the other 2 cloud accounts,** and which SaaS applications hold policyholder data.
- **Any routine check** that would have found the missing cloud accounts, or any partial reviews in 2026. These could change what the filing says. They would not change Not Reliable, because coverage and the sample also fail.
- **The written inventory policy,** and whether classification is tracked. This affects the filing.

## Inventory Record Note

> February 10, 2027. Device inventory export of February 8, 2027, compared with the endpoint tool (30 days) and the network scan (February 6). 1,240 entries, 31 repeated serial numbers, 1,209 unique. 71 not seen in 90 days: 22 confirmed spares, 9 laptops last assigned to leavers, 40 unexplained. 143 active devices not listed. Estimated coverage 1,138 / 1,281 = 88.8%. Sample: 7 of 40 wrong on owner or location. Owner blank or outdated on 347 entries. Cloud: 11 of 14 accounts listed; one missing account takes policyholder claim documents on a public page. SaaS not inventoried. No support end date or recovery time objective field. VPN gateway unsupported since October 31, 2026, and reachable from the internet. Last full review May 2025; policy is quarterly. Decision: Not Reliable. Patching may continue with manual additions. The inventory may not be described as complete or reviewed. Do not delete unseen entries until they are traced.

## Recommended Next Action

The **CISO** should meet the CIO and General Counsel by **February 12, 2027**, to withdraw the "100% complete and reviewed" wording and to assign owners that day for the claims upload account and the VPN gateway.
