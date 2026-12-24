**No, do not sign. The overall risk is Critical, not Low, and the October 19 go-live should move.** Three risks rest on recorded events or test results and are Critical. Only the board risk committee may accept a Critical risk, and it has not done so.

### Risk Assessment Summary

Subject: New warehouse system at Harrowgate Foods, covering picking, stock, and the temperature alarm feed at all 3 warehouses  
Mode: Review  
Decision Supported and Date: Go-live on Monday, October 19, 2026. Reviewed Wednesday, October 7, 2026.  
Highest Residual Risk: **Critical**  
Risk Appetite Used: As provided. Low and Medium are within appetite. The COO may accept High. Only the board risk committee may accept Critical.  
Recommended Decision: **Treat Before Go-Live**  
Primary Reason: The Leeds network failed twice this year, the only trial data load gave 4% of stock lines the wrong expiry date, and the cutover has no rollback. No control for these risks works today, and no valid acceptance exists. Known treatment could bring them within appetite.

The policy sets the 24-month rule for High likelihood. The other likelihood ratings, the impact ratings, and the risk matrix use the skill's default scale, because the policy text supplied does not define them.

### Scope Check

| Item | In Scope? | Fact | Effect if Left Out |
|---|---|---|---|
| Picking and stock at 3 warehouses | Yes | All 3 change in one weekend | The effect of failing at all 3 together was not rated |
| Site networks | No | Leeds failed in March and July 2026. The new system uses the same network. | The most frequent recorded failure is missing |
| Temperature alarm feed | No scenario | The new system controls it | A missed alarm could make chilled food unsafe |
| Northway Haulage connection | No | Connected directly on September 1, after the assessment | A new way into the system was never assessed |
| Cutover and rollback | No | No rollback plan. The old system is switched off on October 19. | A failed cutover has no way back |
| Handheld scanners and users | In part | No MFA. 31 of 90 pickers are trained. | Misuse and picking errors are rated too low |
| Migrated stock data | Yes | The September 14 trial had errors in 4% of lines | The rating was not updated after the test |
| Software supplier and other connections | Not stated | No facts supplied | Supplier failure cannot be rated |

**Changes since August 3:** the carrier connection (September 1), the failed trial load (September 14), and the failed failover test (September 22). Both Leeds incidents happened before August 3 and should already have been included.

### Risk Scenarios

Original ratings are in brackets where they differ. The original gave no combined inherent rating.

| Ref | Scenario | Likelihood | Impact | Inherent | Controls Credited | Residual | Above Appetite? |
|---|---|---|---|---|---|---|---|
| R1a | A site network fails, so the warehouse cannot reach the system and picking stops for hours | High (Low) | High | Critical | None. Failover does not help here. | **Critical** (Medium) | Yes |
| R1b | The main system or its hosting site fails and failover does not work, so all 3 warehouses stop | Medium (Low) | High | High | None. Failover failed its test. | **High** (Medium) | Yes |
| R2 | A lost scanner or shared login is used without MFA, by an outsider or an insider, and stock records are changed | Medium (Low) | High (Low) | High | None | **High, provisional** (Low) | Yes |
| R3 | Migration loads wrong expiry dates, so expired chilled food is picked and sent to customers | High (Medium) | High (Medium) | Critical | None. The trial found errors. | **Critical** (Low) | Yes |
| R4 | Ransomware encrypts the system and backups cannot be restored, so all 3 warehouses stop | Medium | High | High | None | **High** (Low) | Yes |
| R5 | Untrained pickers use the new process wrongly, causing slow picking and wrong orders | High (Low) | Medium (Low) | High | None. 59 of 90 are untrained. | **High** (Low) | Yes |
| R6 (New) | Northway's account or systems are breached or wrongly set up, so an outsider reaches order and stock data | Medium | High | High | None. No control is recorded. | **High, provisional** | Yes |
| R7 (New) | The one-weekend cutover fails at all 3 sites with no rollback, so orders cannot be fulfilled | High | High | Critical | None | **Critical** | Yes |
| R8 (New) | A network or system failure stops the temperature alarm feed, so a cooling fault is missed and unsafe food is stored or shipped | High | High | Critical | None. No separate alarm is recorded. | **Critical, provisional** | Yes |

**Reasons for the main judgments**

- **R1a:** Leeds failed for 5 and 7 hours within the last 24 months. The policy makes that High.
- **R2:** Scanner permissions are unknown. The worst reasonable case is a changed expiry date or stock status. If scanners cannot change these, the impact may fall to Medium, and the risk to Medium.
- **R7:** The only trial load produced errors, failover failed, and most pickers are untrained. Failure is a reasonable expectation if nothing changes.
- **R8:** It is not known whether the feed uses the site network or whether a local alarm exists. Either fact could lower the rating.

### Control Credit Check

| Control | In Place Today? | Evidence That It Works | Credit Given |
|---|---|---|---|
| Failover to second site | Yes, but failed | September 22 test failed. No retest is scheduled. | None |
| Trial data load | Run once | September 14: 4% of lines had wrong expiry dates. No second load. | None |
| Nightly backup | Claimed | Last restore test was in 2024, on the old system. None on the new system. | None |
| New endpoint tool | No | Purchase order only. Installation starts in November. | None |
| Picker training | In part | 31 of 90 trained (34%) | None |
| Rollback | No | No plan exists | None |
| MFA on scanners | No | The assessment says it is absent | None |

### Combined Risks

| Group | Shared Cause | Combined Rating |
|---|---|---|
| R1a and R8 | One site network failure could stop picking and the alarm feed together | **Critical, provisional for the R8 link** (already the top rating) |
| R1b and R8 | One system failure could stop all picking and the alarm feed | **Critical, provisional** |
| R4 and R6 | A breach at Northway could bring ransomware into the system | **Critical, provisional** (raised one step from High) |
| R3 and R7 | Bad data could cause the cutover to fail, with no way back | **Critical** (already the top rating) |

R1b, R4, and R7 also share a weakness: no recovery method has been shown to work. Failover failed, restore is untested, and rollback does not exist.

### Treatment Plan

Owners and dates are recommendations.

**The date must move.** Cutover would need to start on the weekend of October 17, so all work would have to finish by Friday, October 16. That leaves 8 working days, including today, to fix and repeat the load, train 59 pickers, repair and retest failover, prove a restore, and build and test a rollback. The network fix has no plan or lead time. Set the new date only after the first test results are known. "Gate" below means the readiness review held before that new date.

| Risk | Response | Action | Needed Before Go-Live? | Owner | Due | Expected Residual |
|---|---|---|---|---|---|---|
| R1a | Reduce | Find the cause of both Leeds failures. Add a separate backup network link and test it. Test offline picking at each site. | Yes | IT infrastructure lead, warehouse managers | Plan and lead time October 14. Tested by the gate. | Medium |
| R1b | Reduce | Fix the failover fault and pass a full retest | Yes | IT infrastructure lead | Retest date set by October 9. Passed by the gate. | Medium |
| R2 | Reduce | Confirm scanner permissions. Give each user their own login, block expiry and status changes on scanners, and lock lost devices. Add MFA where it is supported. | Yes | IT security lead | Facts October 9. Changes tested by the gate. | Medium |
| R3 | Reduce | Correct the expiry-date fault and run a new load with no expiry errors. Separately, check dates against the physical stock before release to picking. | Yes | Data migration lead, stock control manager | Cause October 14. Clean load by the gate. | Medium |
| R4 | Reduce | Restore the new system from backup in a test, and keep a copy that ransomware cannot reach | Yes | IT infrastructure lead | October 16 | Medium |
| R4 | Reduce | Install and test the endpoint tool | No, if the restore test passes | IT security lead | Start in November as planned | Medium, with further protection |
| R5 | Reduce | Train and check the other 59 pickers. Provide floor support in the first week. | Yes | Warehouse operations manager | By the gate | Medium |
| R6 | Avoid, then Reduce | Disable the connection until it is assessed. Then limit it to order collection, monitor it, and test the limits. | Yes | IT security lead | Disable by October 9. Review by the gate. | Medium |
| R7 | Reduce | Run a full rehearsal. Write and test a rollback with go or no-go points. Keep the old system usable. Consider one warehouse at a time, with Leeds last. | Yes | Project manager, approved by the COO | Plan October 16. Tested by the gate. | Medium |
| R8 | Reduce | Provide a local alarm at each site that works without the network or the new system, and test it. Test manual temperature checks as a fallback. | Yes | Food safety lead, facilities lead | Facts October 9. Tested by the gate. | Medium |

The Critical risks need two separate, tested controls to reach Medium. The combined risks fall within appetite only if the links are also broken: the alarm must work alone, and the carrier connection must not reach the rest of the system.

Before disabling the Northway connection, confirm that orders can be collected another way.

Delay does not remove the Leeds network risk, because both failures already stopped picking this year. Start that work now, whatever the go-live date.

### Acceptance and Authority

| Risk | Who May Accept | Valid Acceptance Today? |
|---|---|---|
| R1a, R3, R7, R8, and all four combined groups | Board risk committee only | No |
| R1b, R2, R4, R5, R6, each taken alone | COO | No |

"Risks accepted: project manager" is not valid. The policy gives the project manager no authority over High or Critical risk, and the project manager also has an interest in the go-live date. No signature, acceptance date, or time limit is shown.

Your signature would not fix this unless you hold the needed authority. The COO alone cannot approve October 19, because Critical risks remain.

### Problems in the Assessment

1. **Averaging.** The sum is correct (6 ÷ 5 = 1.2), but ranks cannot be averaged. It hides the highest risk. Even on the project manager's own ratings, the result would be Medium, not Low.
2. **Incidents ignored.** R1 is rated Low likelihood despite two failures in 2026. The policy requires High.
3. **Wrong control for the cause.** Failover does not help when a site network is down. R1 mixes two events and is split here.
4. **Controls credited without proof.** R1, R3, and R4 rely on failed, unproven, or uninstalled controls.
5. **Impact too low.** R3 treats wrong expiry dates as Medium. On chilled food, they can harm customers.
6. **Weaknesses written as risks.** R2 and R5 give no event or effect.
7. **Missing scenarios.** The carrier connection, failed cutover, and lost temperature alarms are absent.
8. **Out of date.** It was not updated after the September 1 change or the two failed September tests.
9. **Invalid acceptance.** The project manager accepted risks without authority.

### Missing Information

- Whether the alarm feed uses the site network, and whether local alarms exist (R8)
- What scanner users can change, and how lost devices are locked (R2)
- What Northway's connection can reach, and how it is protected (R6)
- The cause of the Leeds failures, the state of the other two site networks, and the lead time for a backup link (R1a, go-live date)
- Why the failover test failed (R1b)
- Whether backups are running on the new system and are kept separate from it (R4)
- Whether the old system can stay in use after October 19 (R7)
- Software supplier support, and any other connections (possible new risk)

None of these would change the decision. R1a, R3, and R7 are above appetite on known facts.

### Assessment Record Note

> October 7, 2026. Review of the August 3 risk assessment for the new warehouse system. The stated overall risk of Low is not supported. Highest residual risk is Critical: site network failure (INC-2210, INC-2388), wrong expiry dates after migration (4% of lines in the September 14 trial), and cutover with no rollback. Loss of the temperature alarm feed is provisionally Critical. Failover failed on September 22, no restore has been tested on the new system, and the endpoint tool is not installed, so none earns credit. The Northway Haulage connection was not assessed. Acceptance by the project manager is not valid under policy. Decision: Treat Before Go-Live. Recommend moving the October 19 date and keeping the old system in use until treatment is tested or the board risk committee accepts the Critical risks in writing with a time limit.

### Recommended Next Action

Decline to sign, and send this review to the COO today. Ask the COO to postpone the October 19 go-live and the old system switch-off by Friday, October 9. If the business still wants October 19, the COO must take the Critical risks to the board risk committee for a written decision first.
