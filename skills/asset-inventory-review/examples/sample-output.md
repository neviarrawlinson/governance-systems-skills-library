# Sample Output: Asset Inventory Review

Yes, if you add the three new laptops to the scope by hand. The list covers 98.6% of the laptops that were found, and every gap is explained.

### Inventory Review Summary

Inventory and Date: Laptop list, September 14, 2026  
Mode: Review  
Intended Use: Scope for the encryption check next week  
Coverage: 204 / 207 = 98.6%  
Recommended Decision: Reliable  
Can the Intended Use Go Ahead?: Yes with Manual Additions  
Primary Reason: Coverage is above 98%, 96.7% of the sample was right, and the three missing laptops are known, hold no sensitive data, and are due to be added.

### Scope by Asset Type

| Asset Type | In the Inventory? | Independent Source | Gap |
|---|---|---|---|
| Laptops | Yes | Endpoint tool | 3 not listed |
| Servers, cloud, SaaS | On other lists | Not reviewed | Outside this use |

### Reconciliation

| Comparison | Source Count | Matched | Not Listed | Coverage |
|---|---|---|---|---|
| Endpoint tool, last 30 days | 205 | 202 | 3 | 202 / 205 = 98.5% |

- Unique entries: 212 - 2 = 210.
- Listed but not seen by the tool: 210 - 202 = 8. Six are in storage and two are on tour.
- Listed and active: 202 + 2 on tour = 204. The six in storage are not active.
- All active laptops found: 204 + 3 = 207. Coverage: 204 / 207 = 98.6%.

### Data Quality

| Field or Check | Result | Effect |
|---|---|---|
| Repeated serial numbers | 2 of 212 | Would count two laptops twice |
| Owner and location, sample of 30 | 29 right, 96.7% | Acceptable |

### Assets That Need Action Now

| Asset | Why | Rating | Action | Owner | Due |
|---|---|---|---|---|---|
| None | The three unlisted laptops hold no personal data | - | - | - | - |

### Effect on Other Controls

| Control or Figure | How It Uses the Inventory | Effect |
|---|---|---|
| Encryption check | Takes its list of laptops from it | Would miss 3 laptops. The 2 on tour must be checked remotely. |

### Program Issues

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| New laptops are added days after delivery | Medium | A check in that gap would miss them | Add laptops on delivery, before they are handed out | Recommended: IT coordinator | September 30, 2026 |
| Two repeated entries | Low | Small effect on counts | Remove after checking the serial numbers | Recommended: IT coordinator | September 18, 2026 |

### Statement That Can Be Made Today

"On September 14, 2026, the laptop list covered 98.6% of the active laptops that we found. The three missing laptops are new and will be included in the encryption check."

### Missing Information

None that would change the decision.

### Inventory Record Note

The laptop list was compared with the endpoint tool on September 14, 2026. It has 210 unique entries. 204 of 207 active laptops found are listed (98.6%). Three new laptops are not yet listed. Eight listed laptops were not seen by the tool, and all were located. The list is Reliable as scope for the encryption check once the three are added.

### Recommended Next Action

The IT coordinator should add the three costume team laptops before the encryption check starts.
