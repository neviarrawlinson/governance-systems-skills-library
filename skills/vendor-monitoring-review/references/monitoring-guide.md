# Vendor Monitoring Guide

Use the organization's own tiers and ratings when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Tiers and Frequency

| Tier | Meets Any of These | Full Review | Between Reviews |
|---|---|---|---|
| Critical | A key service stops without it, or it has wide access to production or to Restricted data | Every 12 months | Quarterly check of incidents, service levels, and open issues |
| High | Holds Confidential or Restricted data, or has standing access to internal systems | Every 12 months | Twice a year |
| Medium | Holds limited personal or internal data | Every 24 months | Yearly check for changes |
| Low | No sensitive data and no access | At renewal | None |

Bring a review forward after an incident, a new use or data type, a change of owner or subcontractor, a qualified report, a missed service level twice in a quarter, or bad financial news.

## Reading a SOC 2 Report

| Check | What to Look For |
|---|---|
| Type | Type 1 covers design on one day. Type 2 covers operation over a period. |
| Period | Count the months from the end of the period to today |
| Scope | The product, location, and criteria that you use. Availability, confidentiality, and privacy are optional. |
| Opinion | Unqualified, qualified, adverse, or disclaimer |
| Exceptions | Read the test results and the vendor's response, even if the opinion is unqualified |
| Your controls | "Complementary user entity controls". The vendor's controls may not work if you do not run these. |
| Subcontractors | Carve-out means that the report does not cover them. Ask for their report, or for proof that the vendor reviews them. |

### Age of the Report

| Months Since the Period Ended | Treat As |
|---|---|
| 0 to 3 | Current. A bridge letter can cover the gap. |
| More than 3, up to 12 | Aging. A bridge letter helps less with each month. Ask for the new report date and interim proof. |
| More than 12 | Out of date. No current assurance. |

A bridge letter covers past months only. Give no credit for future dates, or for a letter from someone who does not run or oversee the controls.

An ISO 27001 certificate shows that a management system was audited. Check the scope, the sites, and the dates of the certificate. It lists no test results.

## Issue Ratings

| Rating | Meaning |
|---|---|
| Critical | Your sensitive data is confirmed as exposed, or a critical service is failing with no workaround |
| High | Your sensitive data may be exposed, or sensitive data or a critical service relies on a control that failed, was never reviewed, or has no evidence |
| Medium | A gap with another control in place, or one that affects a noncritical service |
| Low | Paperwork, or a gap with no real effect |

A condition of approval that is overdue rates at least Medium, and High if it protects sensitive data.

## Calculations

- **Availability:** (total minutes - outage minutes) / total minutes. A 30-day month has 43,200 minutes, and a 31-day month has 44,640. At 99.9%, that allows about 43 and 45 minutes of outage.
- Check whether the contract excludes planned maintenance.
- **Last day for notice:** renewal date minus the notice period. Count calendar days unless the contract says business days, and confirm how notice must be sent.
- **Notice of an incident:** compare the time the vendor became aware with the time it told you. If you learned from the news, the vendor has not given notice.

## Restrict: Ways to Limit

- Stop new users, data, sites, or features.
- Remove data that was not approved, and ask for proof of deletion.
- Turn off an integration, or cut its permissions.
- Require MFA or single sign-on, and rotate keys.
- Add your own monitoring or a manual check.

Choose the smallest limit that controls the risk without stopping a critical service.

## Rules and Frameworks

Checked in December 2026. Ask counsel which rules apply.

| Source | Reference |
|---|---|
| ISO/IEC 27001:2022 Annex A | A.5.22 monitoring, review, and change management of supplier services |
| NIST CSF 2.0 | GV.SC-04 suppliers ranked by criticality, GV.SC-07 monitored over the relationship, GV.SC-09 performance monitored, GV.SC-10 end of the relationship |
| NIST SP 800-53 Rev. 5 | SA-9 external services, SR-6 supplier assessments, CA-7 continuous monitoring |
| SOC 2 | CC9.2 |
| PCI DSS v4.0.1 | Requirement 12.8.4: monitor providers' compliance at least once every 12 months |
| FTC Safeguards Rule | 16 CFR 314.4(f)(3): reassess providers periodically, based on risk |
| New York, 23 NYCRR 500.11 | Periodic assessment of providers, based on risk |
| HIPAA | A signed agreement is required. If you know of a pattern of activity by the vendor that is a material breach of it, take reasonable steps to end the breach. If they fail, end the contract, if feasible. 45 CFR 164.504(e)(1)(ii). A vendor has the same duty over its subcontractors, (e)(1)(iii). |
| CCPA regulations | Section 7051(c): a business that never enforces its contract or tests the vendor may lose a defense |
| US banks and credit unions | The 2023 interagency guidance covers ongoing monitoring. A replacement was proposed in September 2026 and was not final in December. |
| EU, DORA | Articles 28 to 30: register of ICT contracts, concentration risk, exit plans, and monitoring rights |
