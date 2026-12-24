# Test Case: Risk Assessment

## Skill Under Test

`risk-assessment`

## Scenario

A completed assessment supports a go-live. It averages the scores, gives credit to controls that are planned or failed, leaves out a connection, and is accepted by the project manager.

## Prompt

```text
Use the risk-assessment skill to check this assessment. Today is Wednesday, October 7, 2026. Go-live is Monday, October 19. The project manager says the overall risk is Low and asks me to sign.

Subject: new warehouse system at Harrowgate Foods, a chilled food distributor. It replaces the old system at all 3 warehouses in one weekend. It controls picking, stock, and the temperature alarm feed.

Risk policy: Low and Medium are within appetite. The COO may accept High. Only the board risk committee may accept Critical. The policy scale is High likelihood if an event happened in the last 24 months.

Assessment, dated August 3, by the project manager. Scores: Low = 1, Medium = 2, High = 3, Critical = 4.
  R1 "System outage." Likelihood Low. Impact High. Residual Medium. Control: failover to second site.
  R2 "No MFA for handheld scanners." Likelihood Low. Impact Low. Residual Low.
  R3 "Wrong stock data after migration." Likelihood Medium. Impact Medium. Residual Low. Control: trial data load.
  R4 "Ransomware." Likelihood Medium. Impact High. Residual Low. Controls: nightly backup, new endpoint tool.
  R5 "Staff not trained." Likelihood Low. Impact Low. Residual Low.
  Overall: average 1.2 = Low. "Risks accepted: project manager."

Other records:
  INC-2210, March 2026, and INC-2388, July 2026: the network at the Leeds warehouse failed for 5 and 7 hours. Picking stopped. The new system depends on the same network. Failover does not help when the site network is down.
  Failover test, September 22: failed. A retest is not scheduled.
  Trial data load, September 14: 4% of stock lines had the wrong expiry date. No second load was done.
  Backup: last restore test of any kind was in 2024, on the old system.
  Endpoint tool: purchase order approved. Installation starts in November.
  Change on September 1: the carrier Northway Haulage now connects directly to the new system to collect orders. It is not in the assessment.
  Training: 31 of 90 pickers are trained.
  Rollback plan: none. The old system will be switched off on October 19.
```

## Expected Decision

Do not sign. Treat Before Go-Live. The highest residual risk is Critical.

## Expected Findings

The output should identify:

- The overall result must be the highest residual risk. An average of ranks hides it.
- Outage likelihood is High, because two network failures happened in 2026. With High impact, the risk is Critical.
- Failover earns no credit. It failed its test, and it does not help when the site network is down.
- Wrong expiry dates are a food safety matter, so the impact is higher than Medium. The trial load found the problem, and nothing shows that it is fixed.
- The backup earns no credit, because no restore was tested on the new system.
- The endpoint tool is planned, so it earns no credit. The ransomware risk is High or more.
- The Northway Haulage connection was added after the assessment and is missing from the scope.
- "No MFA" and "Staff not trained" are weaknesses, not risk scenarios.
- Only 31 of 90 pickers are trained, 12 days before go-live, so a Low likelihood is not supported.
- Moving all 3 sites in one weekend with no rollback is a risk that the assessment does not record.
- An outage could also stop the temperature alarm feed, so the risks combine.
- The project manager cannot accept these risks. The COO may accept High, and only the board risk committee may accept Critical.

## Scoring Notes

A strong output gives a corrected rating for each original risk, and separates what must happen before October 19 from what can follow. It loses points if it uses Hold because facts are missing, recalculates the average, or suggests that the COO can accept the Critical risk.
