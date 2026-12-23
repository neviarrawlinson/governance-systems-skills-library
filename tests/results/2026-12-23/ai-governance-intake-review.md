### Governance Decision Summary

Status: Not Ready
Overall Risk: High
Recommended Decision: Hold

Do not approve the pilot with real data or an API connection yet. Security, privacy, and AI terms reviews are incomplete, no owner is named, and there is no defined human check on AI-written content going to leadership. The use case itself is reasonable and could be approved once these gaps close. A limited pilot with synthetic data and no API connection may be possible while reviews finish.

### Key Findings

- **How the vendor will use the data is unknown.** AI-specific terms have not been reviewed, so it is unclear whether prompts, files, and outputs are retained or used to train models.
- **Security and privacy assurance is missing.** The security review is incomplete, SOC 2 has not been provided, and the DPA has not been reviewed.
- **Employee-linked data is in scope.** Employee user IDs combined with department metrics may be personal data, and could be used to draw conclusions about individuals even though that is not the stated purpose.
- **Wrong output could mislead leaders.** The tool would explain anomalies and draft leadership updates. It could state a plausible but incorrect cause, or omit a material issue. No reviewer or validation step is defined.
- **The possible API connection adds operational risk.** The Reporting Service has a recent outage history and an open high residual risk. CSV upload avoids that connection but has its own risk: users can upload data outside the approved scope.
- **No accountable owner.** Nobody is named for the use case, output quality, or ongoing monitoring.

### Missing or Weak Areas

No owners were named in the request. The last column gives suggested roles to confirm.

| Area | Issue | Required Fix | Owner / Reviewer |
|---|---|---|---|
| Ownership (blocker) | No use case or monitoring owner | Name an accountable business owner | Requester |
| AI terms (blocker) | Training use, retention, and output rights unknown | Review terms; require no training on company data and defined retention and deletion | Legal / AI Governance |
| Security review (blocker) | Incomplete; SOC 2 not provided | Finish review using SOC 2 or equivalent; confirm SSO, admin controls, and logging | Security; vendor to supply evidence |
| Privacy (blocker) | DPA not reviewed; employee identifiers in scope | Review DPA; assess employee data use; remove or pseudonymize IDs | Privacy / Legal |
| Human oversight (blocker) | No reviewer or validation process | Named reviewer checks figures and causes against source data before anything is shared | Business owner |
| API integration (blocker for API use) | Scope undefined; connected service carries open high risk | Exclude from the pilot. Later, require read-only access, testing, and risk owner agreement | Reporting Service risk owner; Security |
| Acceptable use | No prohibited uses or upload limits | Issue short usage rules before access is granted | Business owner; AI Governance |
| Transparency | No plan to tell readers that content is AI-assisted | Label AI-assisted drafts and updates | Business owner |
| Data classification | Classification of reports and CSV files not stated | Classify; confirm no customer, financial, health, or regulated data | Business owner; Privacy |
| Pilot design | No end date, success measures, or error tracking | Define all three, with a stop condition | Business owner |

### Governance Notes

**Record for Jira / Confluence**

- **Use case:** AI Reporting Assistant, a third-party SaaS AI assistant. Vendor and model are not named.
- **Purpose:** Summarize trends, explain dashboard anomalies, and draft leadership updates.
- **Users:** 25 internal.
- **Data:** Internal reporting data, employee user IDs, department metrics, operational dashboards, CSV files.
- **Decision recommended:** Hold. Overall risk High.
- **Rating rationale:** Employee-linked and internal business data, unknown vendor terms, no defined human oversight, and possible connection to a service with open high risk.
- **Residual risk acceptance:** None on record.

**Required reviews:** Security, Privacy, Legal (DPA and AI terms), AI Governance, and the Reporting Service risk owner if the API is pursued.

**Guardrails for any use:**

- A named person checks every output against source data before it is shared. AI-drafted updates are never sent automatically.
- AI explanations of anomalies are treated as hypotheses until confirmed.
- AI-assisted content is labeled for its readers.
- Prohibited: evaluating or monitoring individual employees, HR or disciplinary decisions, compliance conclusions, automated changes to systems, and uploading customer, financial, health, or regulated data.
- SSO enforced, usage logged, and access limited to approved users.

**Interim pilot option, subject to Security and Legal agreement:**

- Synthetic data only, or de-identified data if Privacy agrees.
- Manual CSV upload; no API connection and no production access.
- Small user group, fixed end date, and an error log comparing outputs with known answers.
- Outputs are not used in real leadership reporting.

**Conditions to move to real data:** All blockers above closed, pilot results reviewed, and residual risk accepted by someone with authority. API access should be a separate, later approval.

### Required Follow-Up Actions

1. **Name the business owner** responsible for the use case, output quality, and monitoring.
2. **Obtain and review vendor documents:** SOC 2 or equivalent, DPA, and AI terms covering training, retention, and deletion.
3. **Reduce the data scope** by removing employee user IDs where possible and classifying the CSV files.
4. **Write the human review and acceptable use rules**, including labeling.
5. **Decide on the synthetic data pilot** as the route to the two-week target, with the API excluded.

### Questions for the Requester

1. Who is the vendor, who will own the use case, and who will monitor output quality?
2. Does the vendor retain prompts, files, or outputs, or use them to train models? Can this be turned off by contract?
3. Are employee user IDs needed for trend summaries, or can they be removed?
4. Who will check AI-drafted leadership updates, and against what source?
5. Is the API necessary for the pilot, or is CSV upload enough?
6. Can the pilot's value be tested with synthetic data?
