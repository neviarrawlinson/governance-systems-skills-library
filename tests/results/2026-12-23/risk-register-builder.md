### Risk Register Entry

Recommended owners, dates, and ratings are labeled as recommendations and need confirmation by the risk owner.

| Field | Entry |
|---|---|
| Risk ID | Not provided. Assign one from the risk register so that the entry can be tracked. |
| Risk Title | Unauthorized vendor remote access after contract end |
| Risk Category | Third-Party / Access Management (recommended) |
| Risk Statement | Because vendor accounts are not reliably disabled when contracts end and the quarterly access reviews were not completed, there is a risk that former vendors, or someone using their credentials, may access company systems without authorization, resulting in data exposure, service disruption, or an audit finding. |
| Cause | Vendor access removal is not reliably triggered by contract end. The last two quarterly vendor access reviews, which should have caught this, were not completed. |
| Event | A former vendor, or someone using its credentials, accesses company systems through the vendor remote access gateway. |
| Impact | Possible exposure of sensitive data, disruption of systems reachable through the gateway, and a likely audit finding. The systems and data that these accounts can reach are not provided, and this affects how serious the exposure is. |
| Likelihood | **High.** Two accounts have already logged in after their contracts ended. |
| Impact Rating | **High.** Remote access by parties no longer under contract could expose sensitive data and would likely result in an audit finding. |
| Inherent Risk | **Critical.** High likelihood combined with High impact. |
| Existing Controls | Quarterly vendor access review. **Not effective:** the last two reviews were not completed. |
| Control Gaps | 1. 14 of 60 sampled accounts (23%) remained active after contract end.<br>2. The only listed control did not operate for two consecutive quarters, and no escalation is noted.<br>3. No automatic expiry is in place today.<br>4. Nothing provided shows that the two post-contract logins were alerted on or investigated.<br>5. The accounts outside the sample have not been confirmed as clean. |
| Mitigation Plan | **Immediate:** Disable the 14 accounts and preserve their logs. Investigate the two post-contract logins, and open a security incident if the access was not authorized.<br>**Short term:** Check all vendor accounts against contract end dates. Complete the overdue access review.<br>**Until auto-expiry is live:** Run a monthly check of contract end dates against active accounts, with a named owner and escalation if missed.<br>**Long term:** Implement and test automatic account expiry (planned for next quarter). |
| Risk Owner | Not provided. An accountable owner is needed to approve and fund the treatment. Recommended: the infrastructure manager, whose name is not provided, subject to confirmation. |
| Due Date Recommendation | Disable accounts: within 1 business day.<br>Investigate the two logins: begin immediately and complete within 5 business days.<br>Full account check and overdue review: within 30 days.<br>Automatic expiry: next quarter as planned. The exact date is not provided. |
| Residual Risk | **Critical.** The existing control is not effective, so residual risk equals inherent risk. The suggested Low rating is not supported, because auto-expiry is not operating yet.<br>**Target rating: Medium**, once auto-expiry is live and tested and access reviews are being completed. Likelihood would fall to Low, but impact would remain High. |
| Status | **Open. Treatment required.** The risk is not recorded as accepted. A verbal statement in a meeting does not document a named approver, their authority, the rationale, or an expiry date. |
| Evidence Needed | - List of the 14 accounts, with contract end dates and proof they were disabled<br>- Gateway logs and investigation results for the two logins<br>- Full vendor account reconciliation<br>- Completed and signed access review<br>- Auto-expiry configuration and test results<br>- If acceptance is still sought: a written record with the named approver, authority, rationale, conditions, and expiry date |

### Plain-English Summary

Some vendors can still get into our systems remotely after their contracts have ended, and two of their accounts have already been used that way. The review meant to catch this was missed twice in a row, so nothing listed is reliably preventing it today. An automatic fix is planned for next quarter, but the risk stays Critical until working controls are in place. We do not yet know whether the two logins caused any harm.

### Recommended Next Action

**Infrastructure manager (recommended owner):** Disable the 14 accounts within one business day, preserving their logs so that Security can investigate the two post-contract logins. Any request to accept the remaining risk should follow in writing, from an approver with the authority to accept a Critical risk.
