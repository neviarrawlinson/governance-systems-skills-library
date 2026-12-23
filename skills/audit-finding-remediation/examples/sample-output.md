# Sample Output: Audit Finding and Remediation Tracking

### Finding Summary

Finding: Quarterly restore tests were not performed for the Dispatch System  
Mode: Write and Plan  
Severity: High (recommended, using the skill's default scale)  
Status: Open  
Overdue: No  
Decision: Issue the finding, with the cause marked as unverified. Return the management response for revision, because it corrects the missed test but not the cause.

### Finding Statement

| Element | Detail |
|---|---|
| Condition | From January to June 2026, no restore test was performed for the Dispatch System in either quarter (0 of 2). The Payroll System had both tests (2 of 2). |
| Criteria | The Backup Standard requires a restore test every quarter for critical systems. |
| Cause | The Dispatch System moved to a new platform in December and was not added to the restore test schedule. The infrastructure manager stated this, and it has not been verified. Why the move did not trigger a schedule update: Not determined. |
| Effect | Actual: none reported. Potential: Dispatch backups may not restore after a failure, which could extend an outage. |
| Recommendation | Management should make sure that new and migrated critical systems are added to the restore test schedule, and that missed tests are detected. |

### Action Plan

| Action | Fixes Cause or Symptom | Owner | Due Date | Evidence Needed to Close | Status |
|---|---|---|---|---|---|
| Run a restore test for the Dispatch System | Symptom | Infrastructure team. Named person: Not provided. | August 15, 2026 | Test record with date, data restored, result, and tester | Proposed by management |
| Add a schedule update to the migration and go-live checklist | Cause | Not provided. Recommended: infrastructure manager | Not provided | Updated checklist, and one completed example | Recommended |
| Compare the critical system list with the restore test schedule each quarter | Cause | Not provided. Recommended: infrastructure manager | Not provided | Two completed quarterly comparisons | Recommended |

### Issues to Resolve

| Issue | Why It Matters | Required Fix | Owner |
|---|---|---|---|
| The response only runs the missed test | The next migrated system could be missed in the same way | Add actions that address the cause | Infrastructure manager |
| The owner is a team | No one person is accountable | Name one owner | Infrastructure manager |
| Other migrated systems were not checked | The problem may be wider than the Dispatch System | Compare all critical systems with the schedule | Infrastructure manager |
| No interim protection is described | Restore ability is unproven until the test is done | Consider running the test before August 15 | Infrastructure manager |

### Validation Plan

A person outside the infrastructure team should inspect the Dispatch restore test record, compare the full critical system list with the schedule, and confirm that restore tests were completed for two consecutive quarters. Close the finding if every critical system is scheduled and both quarters are complete.

### Tracker Note

No restore test was performed for the Dispatch System in Q1 or Q2 2026, although the Backup Standard requires one each quarter. The system was not added to the test schedule after a platform move in December. The management response covers the missed test but not the cause. The response was returned for a named owner, actions that address the cause, and a check of other migrated systems.

### Recommended Next Action

The infrastructure manager should revise the response to add a named owner and an action that keeps the restore test schedule current.
