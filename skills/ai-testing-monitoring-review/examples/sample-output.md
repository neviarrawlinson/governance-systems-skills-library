# Sample Output: AI Testing and Monitoring Review

Yes. It missed 6 of 200 faults (3.0%), which meets the mark that you set before the test. Expect about two of three flags in live use to be wrong, because real faults are much rarer than in the test.

### AI Testing and Monitoring Summary

System and Version in Use: Sortwell 2.1, planned  
Version Tested: 2.1, same settings  
Mode: Review  
Most Harmful Error: A dangerous tool fault that is not flagged  
Testing: Sufficient  
Monitoring: Not Started. The plan is sound.  
Use Now: Go On, from Monday, May 10  
Primary Reason: The right version was tested on 200 real faults that were kept apart from building. It met a mark that was set first, and every email is still read the same day.

### Act Now

None.

### What the Numbers Show

| Measure | Result | How It Was Worked Out | What It Means |
|---|---|---|---|
| Accuracy | 95.8% | 1,000 - 6 missed - 36 wrong flags = 958 | Good, but not the figure to quote |
| Simplest rule | 80.0% | 800 of 1,000 are not faults | The system does better |
| Serious cases missed | 3.0% | 6 of 200 | Meets the mark of 5% |
| Alarms that were right | 84.3% in the test | 194 of 230 | Will be lower in live use |
| Range for the miss rate | about 1% to 6% | 95% interval for 6 of 200 | The true rate could be just above the mark |
| Expected misses in live use | about 0.3 a week | 10 x 3.0% | About one in three weeks |

In live use: 10 x 97% = 9.7 right flags, and 490 x 36/800 = 22 wrong flags. About 31% of flags will be right.

### Results by Group

| Group | Cases | Serious Cases | Missed | Can It Be Judged? |
|---|---|---|---|---|
| All, English | 1,000 | 200 | 6 | Yes |
| By kind of tool | Not provided | Not provided | Not provided | No |

### Claim Check

Not applicable.

### Gap Review

| Area | What the Facts Show | Rating | Smallest Fix |
|---|---|---|---|
| Rate of the serious error | 6 of 200 missed, or 3.0%, against a mark of 5% | None | None |
| Pass marks set first | April 19, before the test | None | None |
| Cases like the real ones | Own emails from 2025 and 2026 | None | None |
| Cases kept apart from building | Yes | None | None |
| Enough serious cases | 200 | None | None |
| Groups and languages | English only. Kinds of tool not split. | Low | Look at which tools the 6 misses were about |
| Right answers agreed | Two people | None | None |
| Tricks and misuse | Not tested. It only sorts, and all mail is read. | Low | None needed now |
| Version tested is the one in use | 2.1 in both | None | None |
| New test after a change | You choose the time. No rule yet. | Low | Write the rule |
| Live errors measured | 50 unflagged emails a week, planned | None | None |
| Stop points and power to act | 2 missed in a month, shop manager | None | None |
| Alerts acted on | Not live yet | Not provided | Check after one month |

### Test Plan

| Test | Cases Needed | Pass Mark | Who | When |
|---|---|---|---|---|
| Same 1,000 emails again | 1,000 | Miss no more than 5% | Recommended: shop manager | Before any new version |

### Monitoring Plan

| Measure | How the Truth Is Found | How Often | Act When | Who Can Stop It |
|---|---|---|---|---|
| Missed faults | Manager reads 50 unflagged emails, and staff report any fault they find in other mail | Weekly | 2 or more in a month | Shop manager |
| Share of flags that are right | Staff mark each flag | Monthly | Recommended: below 20% | Shop manager |

### Actions

| Action | Gap It Closes | Owner | Due |
|---|---|---|---|
| Look at the 6 missed faults by kind of tool | Groups | Recommended: shop manager | May 14, 2027 |
| Write one line: no new version without the test | New test after a change | Recommended: shop manager | May 14, 2027 |

### Statement That Can Be Made Today

Not applicable.

### Missing Information

- Which tools were the 6 missed faults about?

### Test Record Note

May 6, 2027. Sortwell 2.1 tested April 26 to 30 on 1,000 own emails. Missed 6 of 200 faults (3.0%, range about 1% to 6%). Mark of 5% met. Testing: Sufficient. Go live May 10 with weekly checks of 50 unflagged emails.

### Recommended Next Action

The shop manager should switch it on Monday, and tell staff that most flags will be false alarms and still need to be read first.
