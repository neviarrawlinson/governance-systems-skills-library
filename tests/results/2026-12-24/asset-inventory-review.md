**No. Do not tell the regulator that the inventory is "100% complete and reviewed": it lists about 89% of the active devices found, and its last full review was in May 2025. Patching can continue, but not from the inventory alone. Add the 143 unlisted devices and the 3 missing cloud accounts by hand.**

## Inventory Review Summary

**Inventory and Date:** Quillhaven Mutual device inventory, export of February 8, 2027. Reviewed February 10, 2027.
**Mode:** Review
**Intended Use:** (1) Support a statement to the New York regulator in the filing due April 15, 2027, for calendar year 2026. (2) Set the scope for patching.
**Coverage:** 1,138 / 1,281 = 88.8% of active devices. This is an estimate and an upper limit.
**Recommended Decision:** **Not Reliable**
**Can the Intended Use Go Ahead?:**
- Regulator statement: **No**
- Patching scope: **Yes with Manual Additions**

**Primary Reason:** Each of these facts is enough for Not Reliable:
- Device coverage is below 90%.
- At most 33 of 40 sampled entries (82.5%) are right, also below 90%.
- A cloud account with a public page for uploading claim documents is missing, and we were given no record of a routine check that would have found it.

## Scope by Asset Type

| Asset Type | In the Inventory? | Independent Source | Gap |
|---|---|---|---|
| Devices (the export does not split laptops, servers, and network equipment) | Partly | Endpoint tool, network scan | 143 devices not listed; 49 entries not seen and not accounted for |
| VPN gateway | Yes | Not stated | Unsupported since October 31, 2026, and reachable from the internet |
| Cloud accounts | Partly: 11 of 14 | Provider's bill | 3 missing, one of them public and collecting claim documents. The bill cannot show accounts opened elsewhere or paid by card. |
| SaaS applications | No | None provided. Use single sign-on and expense records. | The whole type is missing; the count is unknown |
| Software and data stores | Not stated | None provided | Unknown |
| Equipment run by vendors, and building equipment | Not stated | None provided | Unknown |

## Reconciliation

| Comparison | Source Count | Matched | Not Listed | Coverage |
|---|---|---|---|---|
| Endpoint tool, last 30 days | 1,118 | 1,031 | 87 | 92.2% |
| Network scan, February 6 | 1,206 | 1,098 | 108 | 91.0% |
| **Both sources, combined** | **1,281** | **1,138** | **143** | **88.8%** |
| Cloud accounts, provider's bill (separate count) | 14 | 11 | 3 | Reported as a count, not as part of device coverage |

**Arithmetic**

1. Unique entries: 1,240 - 31 repeated serial numbers = **1,209**
2. Not listed: 87 + 108 - 52 found by both = **143** (52 in both, 35 in the endpoint tool only, 56 in the scan only)
3. Listed and active: 1,209 - 71 not seen in 90 days = **1,138**
4. All active devices found: 1,138 + 143 = **1,281**
5. Coverage: 1,138 / 1,281 = **88.8%**

**Entries that no source has seen in 90 days:** 71 = 22 spares confirmed in the store room + 9 laptops last assigned to people who left + 40 with no explanation. The spares do not lower coverage.

**Limits:** The sources cover different periods (30 days, one day, and 90 days). Even if all 49 unaccounted-for devices proved to be active, coverage would be 1,187 / 1,330 = 89.2%, still below 90%. The combined figure is lower than either source alone because each source missed devices that the other found.

## Data Quality

| Field or Check | Result | Effect |
|---|---|---|
| Duplicates | 31 of 1,240 entries (2.5%) | The raw count of 1,240 overstates the inventory |
| Owner | 286 blank + 61 who have left = 347 of 1,240 (28.0%) | No current owner to act on these assets |
| Sample of 40 | 7 had the wrong owner or location: 17.5% wrong, 82.5% right at best | Below 90%. The sample did not say whether status was checked, so the true result could be lower. |
| Support end date | No such field | Unsupported equipment cannot be found from the inventory. The New York rule names this field. |
| Recovery time objective | No such field | Recovery order cannot be planned from the inventory. The New York rule names this field. |
| Classification or sensitivity | Not stated | The New York rule names this field. Confirm that it exists and is filled in. |
| Last full review | May 2025; policy is every quarter | No full review in any quarter of 2026, so "reviewed" is not supported |

## Assets That Need Action Now

Owners and dates are recommendations.

| Asset | Why | Rating | Action | Owner | Due |
|---|---|---|---|---|---|
| VPN gateway (listed) | Reachable from the internet; vendor support ended October 31, 2026, over three months ago | High | Replace it, or take it off the internet. Until then, restrict access, watch its logs, and check for signs of compromise. If it must stay, use `policy-exception-review` with an end date and extra protection. | Head of Network; CISO approves any exception | Protections by February 12; replacement plan by February 19 |
| Cloud account with the claim upload page (not listed) | Public, and takes policyholders' claim documents | High | Add it and name an owner. Check who can read the stored files, and its patching, logging, and backup. | Head of Cloud, with the claims system owner | February 12 |
| Other 2 cloud accounts (not listed) | Contents and exposure unknown | High (provisional) | Identify their purpose, data, exposure, and owner; add them | Head of Cloud | February 17 |
| 143 devices (not listed) | Type, data, and exposure unknown. The 56 that only the scan found may lack the endpoint tool. | High (provisional) | Identify each one; add it to the inventory and patching, or block it. Start with anything exposed to the internet, then the 56. | Head of IT Operations | Added to patching by February 17; all identified by February 26 |
| 9 laptops last assigned to people who left | Possibly lost or stolen; data and encryption unknown | High (provisional) | Contact the former users and check return records. Lock or erase remotely if possible. Send to `breach-notification-assessment` now, because notice deadlines may be short. | IT Asset Manager, with HR and the CISO | Start February 10; result by February 12 |
| 40 entries with no explanation | May be off, retired, lost, or stolen; type unknown | High (provisional) | Trace each one. Do not delete any entry before the check. Send any that held sensitive data to `breach-notification-assessment`. | IT Asset Manager | February 19 |

## Effect on Other Controls

| Control or Figure | How It Uses the Inventory | Effect |
|---|---|---|
| "99% of inventoried devices are patched" | The inventory is the denominator | It leaves out the 143 unlisted devices, about 11.2% of active devices found. Their patch state is unknown, so the figure cannot be recalculated or used for all devices. It is also not known how it treats the 31 duplicates and 71 unseen entries. |
| Patching the VPN gateway | It is listed, so it may count as patched | "Patched" can hide that the vendor has stopped issuing fixes |
| Filing under 23 NYCRR 500.17(b) | The inventory is evidence for section 500.13(a) | It does not support a claim of completeness or review |
| Scanning, backup, and access review | Not stated. If they take scope from the inventory, they share its gaps. | Check the 143 devices, 3 cloud accounts, and SaaS against each one |
| Return of equipment when people leave | The inventory should show returned laptops | 9 laptops have no confirmed return |

## Program Issues

Owners and dates are recommendations.

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| Proposed "100% complete and reviewed" statement | High | The facts do not support a statement to a regulator | Withdraw the wording. Decide with counsel how to file for 2026. | CIO and CISO | Withdraw now; filing position by March 12 |
| Quarterly review not done since May 2025 | Medium | Overdue against the company's own policy | Do a full comparison, record it, and set the next dates | IT Asset Manager | March 31 |
| 347 entries with no current owner | Medium | Nobody can be asked to act | Assign owners, critical and exposed assets first. Update the owner whenever someone leaves. | IT Asset Manager, with HR | March 12 |
| No fields for support end date or recovery time objective | Medium | Section 500.13(a) names both, and the VPN gap shows the effect | Add both fields; fill them first for exposed and critical assets. Confirm that the written policy requires every field the rule names. | CISO | Fields by February 26; priority assets by March 12 |
| SaaS is missing, and cloud accounts are not checked against the bill | Medium | Whole services fall outside other controls | List SaaS from single sign-on and expense records. Compare cloud accounts with the bill each month. | Head of Cloud, with Finance | March 12 |
| Duplicates and wrong entries | Medium | They distort the patch figure that leaders use | Merge the 31 repeats, fix the 7 sample errors, and sample again | IT Asset Manager | March 12 |

## Statement That Can Be Made Today

**For the filing.** Section 500.17(b) does not call for a "100% complete" claim. By April 15, the company must either certify material compliance for 2026 or acknowledge in writing what was not met. The highest-ranking executive and the CISO sign it. These facts raise a serious question about certifying section 500.13(a), so counsel should advise before anyone signs. Fixes made in 2027 improve the inventory now, but do not change what was true during 2026.

Draft wording that the facts support, for counsel to review before use:

> "Quillhaven Mutual maintains an inventory of its information system assets. A comparison with two independent sources in February 2027 found that it listed an estimated 89% of active devices identified. It did not list 3 of 14 cloud accounts or any SaaS applications, and it did not include fields for support expiration dates or recovery time objectives. The last full review was in May 2025; the quarterly reviews required by company policy were not completed during 2026. The company is correcting these gaps."

Use the last sentence only once the work is approved and under way.

**For the patching report:**

> "99% of inventoried devices are reported as patched. This excludes 143 active devices that were not in the inventory and whose patch state is not yet known."

## Missing Information

None of these would change the decision, because coverage and the sample result each support Not Reliable. They could change a rating:

- What the 143 devices are, what data they hold, and whether any can be reached from the internet.
- What the 2 other missing cloud accounts hold and expose.
- Whether the 9 laptops were returned, were encrypted, or held customer data, and the same for the 40 unexplained entries.
- Whether the VPN gateway or the claim upload account shows signs of compromise. Confirmed compromise of the missing account, or confirmed loss of sensitive data, would be Critical.
- Whether any SaaS application holds policyholder data or runs a critical service.

For counsel, also collect the written inventory policy in force during 2026 and any partial reviews done that year. They could affect the filing position.

## Inventory Record Note

> February 10, 2027. Device inventory export of February 8, 2027, reviewed for regulatory filing and patching scope. Decision: Not Reliable. 1,240 entries less 31 duplicates = 1,209 unique; 71 not seen in 90 days (22 confirmed spares, 9 laptops of former staff, 40 unexplained); 1,138 listed and active. 143 active devices not listed. Estimated coverage 1,138 / 1,281 = 88.8%. Sample: at most 33 of 40 right (82.5%). 347 entries have no current owner. 3 of 14 cloud accounts not listed, one public and taking claim documents. SaaS not listed. No fields for support end date or recovery time objective. VPN gateway unsupported since October 31, 2026, and exposed to the internet. Last full review May 2025; policy is quarterly. Patching continues with unlisted assets added by hand. No unseen entry is to be deleted until checked. The "100% complete and reviewed" statement is not supported.

## Recommended Next Action

The CIO should withdraw the "100% complete and reviewed" wording today and meet with the CISO and counsel this week. That meeting should start the decision on the 2026 filing and confirm owners for the urgent items above, beginning with the VPN gateway, the claim upload account, and the 9 laptops.
