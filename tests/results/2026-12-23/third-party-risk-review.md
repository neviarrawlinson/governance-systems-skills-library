### Governance Decision Summary

Status: Not Ready
Overall Risk: High
Recommended Decision: Hold

Do not approve the pilot as proposed. No security assurance evidence has been provided, the DPA is unreviewed, and the vendor would connect to a production service that already has a recent outage and an open high residual risk. The relationship could be approved once these are resolved. The two-week target is realistic only if the vendor supplies its evidence quickly. A limited trial with synthetic data and no API connection is a possible way to keep moving.

### Key Findings

- **No assurance evidence.** SOC 2 has not been provided and the security questionnaire is not complete. There is currently no basis for judging how the vendor protects data.
- **Production connection to an already fragile service.** The API would connect to the production Reporting Service. Added load or a faulty integration could affect its stability, and the request does not say whether the open high residual risk covers new integrations.
- **Employee-linked data is in scope.** Employee user IDs combined with department metrics may be personal data. The DPA has not been reviewed, and storage location, retention, deletion, subprocessors, and breach notification terms are unknown.
- **CSV export weakens control over the data.** Exported files leave the platform's access controls. No limits, logging, or handling rules are described.
- **Access is only partly defined.** SSO for 25 users is a good start, but the request does not say whether SSO is enforced, what the API account can do, or who will review access.
- **"Pilot" does not reduce the risk as proposed.** It uses real data and a production connection, with no end date, success criteria, or exit plan.

### Missing or Weak Areas

Apart from the Reporting Services Team, no owners were named. Other entries are suggested roles to confirm.

| Area | Issue | Required Fix | Owner / Reviewer |
|---|---|---|---|
| Security evidence (blocker) | SOC 2 not provided; no alternative offered | Current SOC 2 Type II covering this product, or ISO 27001 certificate plus penetration test summary; review any exceptions | Vendor to supply; Security to review |
| Questionnaire (blocker) | Not completed | Complete and assess | Vendor; Security |
| Privacy and contract (blocker) | DPA not reviewed; location, retention, deletion, subprocessors, and breach terms unknown | Review DPA and subprocessor list; agree missing terms | Privacy / Legal |
| Production integration (blocker) | API scope, permissions, and load are undefined | Read-only, least-privilege access; rate limits; tested off switch; non-production test first | Reporting Services Team; Security / Architecture |
| Existing Reporting Service risk (blocker) | Recent outage and open high residual risk | Risk owner confirms in writing whether a new integration is acceptable, and on what terms | Reporting Service risk owner (not named) |
| Data scope | Need for employee user IDs is not explained; no classification given | Remove or pseudonymize IDs where possible; classify the data | Reporting Services Team; Privacy |
| Access management | SSO enforcement, roles, admin access, and reviews not stated | Enforce SSO, name admins, disable local logins, schedule user and service account reviews | Reporting Services Team; Identity and access team |
| CSV export | No restriction or logging described | Limit to named roles, log exports, define storage and deletion rules | Reporting Services Team |
| Operational readiness | Criticality, dependent teams, support, and exit plan not stated | Document pilot criteria, end date, support contact, and data return and deletion on exit | Reporting Services Team |

A BAA is not indicated by the data described. Confirm that no PHI, customer, or financial data appears in the reports or CSV files.

### Governance Notes

**Record for Jira / Confluence**

- **Vendor:** InsightDash Analytics, SaaS reporting and analytics.
- **Business owner:** Reporting Services Team. The individual requester and accountable owner are not named.
- **Purpose:** Improve internal reporting dashboards.
- **Data:** Internal reporting data, employee user IDs, department metrics, CSV exports.
- **Access:** SSO for 25 users, production Reporting Service API, CSV export.
- **Decision recommended:** Hold. Overall risk High.
- **Rating rationale:** Production access, employee-linked data, and no assurance evidence. The vendor does not appear mission critical at pilot stage, though this is unconfirmed.
- **Missing evidence:** SOC 2 or equivalent, security questionnaire, DPA review, subprocessor list, retention and deletion terms, breach notification terms, API design, and the Reporting Service risk owner's position.

**Conditions before a pilot with real data:**

1. Security evidence and questionnaire reviewed with no unresolved material findings.
2. DPA approved by Privacy / Legal.
3. API access is read-only, least-privilege, rate-limited, and tested outside production.
4. Reporting Service risk owner agrees to the integration in writing.
5. SSO enforced, exports restricted and logged, and access review scheduled.
6. Pilot has an end date, success criteria, and a data deletion step.

**Interim option:** A trial using synthetic data, manual upload only, no API connection, and no employee identifiers. Security should confirm this is acceptable, and terms of use should be checked before anyone signs up.

**Residual risk:** High and not accepted. If all conditions are met, it may fall to Medium, with remaining exposure from exported files and dependence on the Reporting Service. This is an estimate to confirm after the evidence is reviewed.

### Required Follow-Up Actions

1. **Request the evidence package** from InsightDash: SOC 2 Type II or equivalent, penetration test summary, completed questionnaire, DPA, and subprocessor list.
2. **Start the Privacy / Legal review** of the DPA, focusing on data location, retention, deletion, and breach notification.
3. **Get the Reporting Service risk owner's written position** on adding an integration while the high residual risk is open.
4. **Define the API and data scope**, removing employee user IDs unless they are necessary.
5. **Decide whether to run the synthetic data trial** while reviews finish, and reset the target date once the vendor confirms when evidence will arrive.

### Questions for the Requester

1. Who is the named individual accountable for this vendor, and what is driving the two-week deadline?
2. Are employee user IDs necessary, or can they be removed or pseudonymized?
3. Could any report or CSV file contain customer, financial, health, or other sensitive data?
4. Does the API need write access, and could the pilot use a non-production copy or scheduled extract instead?
5. What caused the recent outage, has it been fixed, and who owns the open high residual risk?
6. What are the pilot's end date, success criteria, and exit plan?
