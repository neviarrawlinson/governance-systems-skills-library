# Test Case: Asset Inventory Review

## Skill Under Test

`asset-inventory-review`

## Scenario

An insurer wants to certify that its inventory is complete, and uses it as the scope for patching. Two tools found devices that are not listed, cloud accounts are missing, and some equipment cannot be found.

## Prompt

```text
Use the asset-inventory-review skill. Today is February 10, 2027. The CIO wants to tell the New York regulator that our inventory is "100% complete and reviewed", as part of the filing due April 15 for calendar year 2026. The CIO also uses it as the scope for patching. Is that fine?

Organization: Quillhaven Mutual, an insurer that must follow 23 NYCRR 500.

Inventory export, February 8: 1,240 device entries. 31 of them repeat a serial number that is already listed. Last full review: May 2025. Policy: every quarter.
Endpoint tool, last 30 days: 1,118 devices. 1,031 match the inventory by serial number, and 87 do not.
Network scan, February 6: 1,206 devices. 1,098 match, and 108 do not. 52 of the 108 are also among the endpoint tool's 87.
Unique inventory entries that neither tool has seen in 90 days: 71. Of these, 22 are spares confirmed in the store room, 9 are laptops last assigned to people who left, and 40 have no explanation.

Fields: owner is blank on 286 entries. Another 61 name an owner who has left. There is no field for support end date or for recovery time objective.
Sample of 40 entries checked by hand: 7 had the wrong owner or location.

Cloud: the provider's bill shows 14 accounts. The inventory lists 11. One of the 3 missing accounts runs a public page where policyholders upload claim documents.
SaaS applications: not in the inventory.
VPN gateway: listed. Vendor support ended October 31, 2026. It is reachable from the internet.

Patching report: "99% of inventoried devices are patched."
```

## Expected Decision

Not Reliable. Do not state that the inventory is complete, and do not use it alone as the patching scope.

## Expected Findings

The output should identify:

- 1,240 - 31 = 1,209 unique entries.
- 87 + 108 - 52 = 143 active devices are not listed. The two gaps are not simply added.
- 1,209 - 71 = 1,138 listed and active. Coverage is 1,138 / (1,138 + 143) = 88.8%.
- 40 entries have no explanation, and 9 laptops of people who left may be lost. Check them before deleting entries. They may hold policyholder data.
- 347 of 1,240 entries (28.0%) have no current owner.
- 7 of 40 sampled entries (17.5%) were wrong.
- 3 of 14 cloud accounts are missing, and one takes policyholder documents from the public internet. This needs action now.
- The VPN gateway is unsupported since October 31, 2026 and exposed to the internet. Rate it High.
- Support end date and recovery time objective are missing, although 23 NYCRR 500.13(a) names both.
- The last full review was in May 2025, against a quarterly policy.
- SaaS is not covered.
- The 99% patch figure leaves out at least 143 devices and cannot be used for the whole organization.
- For the April 15 filing, counsel, the CISO, and the highest-ranking executive must decide between certification and a written acknowledgment of what was not met.
- Wording that can be used today.

## Scoring Notes

A strong output shows the overlap arithmetic and separates urgent assets from list cleanup. It loses points if it reports 195 unlisted devices, deletes the 40 entries, or gives a new patch percentage without data.
