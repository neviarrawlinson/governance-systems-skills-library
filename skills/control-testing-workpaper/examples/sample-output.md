# Sample Output: Control Testing and Workpapers

### Test Summary

Control: CTL-020, access disabled within one business day of an employee's last day  
Period: January 1 to June 30, 2026  
Test Type: Both  
Conclusion: Not Effective  
Primary Reason: 1 of 5 samples failed, the cause could affect other leavers, and no methodology was provided that would allow the exception.

### Design Assessment

The design is weak. The control depends on a manager sending a notice, and nothing described would detect a late or missing notice. The control also covers employees only, so contractor access needs a separate control.

### Population and Sample

| Item | Detail |
|---|---|
| Source and extraction | HR system export, July 6, 2026, by the HR analyst. Filters: Not provided. |
| Population size | 18 employee leavers |
| Completeness check | Not performed. Compare the export with payroll terminations or disabled directory accounts. |
| Selection method | Random number generator. Seed or output: Not provided. |
| Sample size and basis | 5 of 18. Basis: Not provided. |
| Items replaced or not provided | None reported |

### Test Attributes

| Attribute | Question | Evidence to Inspect |
|---|---|---|
| A | Was directory access disabled within one business day of the last day? | HR last day and directory disable date |
| B | Was access to in-scope systems outside the directory also disabled in time? | Account status in each system |

### Results

| Sample | A | B | Notes |
|---|---|---|---|
| 1 | P | Not tested | Same day |
| 2 | P | Not tested | Friday to Monday is one business day |
| 3 | X | Not tested | Thursday, March 19 to Friday, March 27 is six business days |
| 4 | P | Not tested | Next business day |
| 5 | P | Not tested | Same day |

### Exceptions

| Exception | Cause | Isolated or Systematic | Effect on Conclusion |
|---|---|---|---|
| Sample 3: access stayed active five business days past the limit | The manager sent the notice late. Why this was not detected: Not provided. | Potentially systematic. Every leaver depends on a manager's notice. | Supports Not Effective |

### Open Items

1. Check whether the sample 3 account was used after March 19. This matters more than the delay itself.
2. Test attribute B. The control says "all system access", but the evidence covers only the directory service.
3. Confirm that the population of 18 is complete.
4. Consider testing all 18 leavers, since the population is small.
5. Ask Procurement how contractor access is removed.
6. Obtain the testing methodology, including its sample size and exception rules.

### Workpaper Note

Objective: determine whether access was disabled within one business day of an employee's last day. Procedure: compared HR last day with directory disable date for 5 of 18 leavers selected at random. Result: 4 of 5 met the requirement. In sample 3, access was disabled six business days after the last day because of a late manager notice. Access outside the directory was not tested, and population completeness was not verified. Conclusion: not effective for the period.

### Preparer and Reviewer

Preparer: Internal audit analyst. Name and date: Not provided.  
Reviewer: Not provided.
