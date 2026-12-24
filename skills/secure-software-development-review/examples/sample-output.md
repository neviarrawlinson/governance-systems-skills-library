# Sample Output: Secure Software Development Review

Yes, version 3.4 can go out on Thursday. The one High finding is in a test tool that does not ship.

### Software Review Summary

Product and Version: Room booking app, version 3.4  
Mode: Release  
Release Decision: Ship with Conditions  
Practice Decision: Not Applicable  
Can the Claim Be Made?: Not Applicable  
Primary Reason: All checks ran on this version, and only Low issues are in what ships.

### Act Now

None.

### Release Blockers

| Finding | In What Ships? | Reachable? | Confirmed By | Rating | What Lifts the Block |
|---|---|---|---|---|---|
| High finding in a test tool | No | No | Open source scan, November 9 | Low | Does not block. The tool is not in the product. |

### Claim Check

Not applicable.

### Code Review Coverage

| Group | Merges | Approved by a Second Person | Not Approved |
|---|---|---|---|
| All merges since version 3.3 | 58 | 58 | 0 |

58 / 58 = 100%.

### Practices

| Practice | What the Records Show | Result | Gap |
|---|---|---|---|
| Design | Review on October 14 | Met | None |
| Review | 58 of 58, no bypass possible | Met | None |
| Testing | Scans on this version, and a failure stops the build | Met | None |
| Open source parts | Fixed versions, SBOM from the build | Met | Update the test tool |
| Secrets | Scan clean | Met | None |
| Build and signing | Built and signed by the pipeline | Met | None |
| Test data | Made up | Met | None |
| Response to reports | Not provided | Not Known | Say how outsiders report a weakness |

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| Error page shows the server version | Low | Helps someone to look for known weaknesses | Remove it in the next version | Recommended: lead developer | December 11, 2026 |
| Old test tool | Low | It does not ship, but it runs in the build | Update it | Recommended: lead developer | December 11, 2026 |

### Rules That May Apply

| Rule or Request | Why It May Apply | What to Check |
|---|---|---|
| Customer contracts | Public libraries may ask for an SBOM | Whether any contract does |

### Statement That Can Be Made Today

Not applicable.

### Missing Information

None that would change the decision.

### Release Record Note

November 10, 2026. Version 3.4 reviewed. 58 of 58 merges approved by a second person. Scans on November 9 found no Critical or High issue in what ships. Decision: Ship with Conditions. Two Low issues are due December 11.

### Recommended Next Action

The lead developer should record the two Low issues, and send version 3.4 to change review for Thursday.
