### Policy Summary

Document: Information Security Policy, section 4, and Access Control Policy, section 6  
Mode: Compare  
Status: **Not Ready** (both policies)  
Primary Reason: The policies contradict each other on role changes, administrator access reviews, and misuse reporting. Current practice misses both versions of the administrator review rule, and no transition plan was provided. The Compliance Manager also wrote both policies, so should not be the one to approve them on Friday.

### Key Findings

1. **Role change (4.1 and 6.2):** One policy allows 24 hours to remove access; the other allows 3 business days.
2. **Administrator reviews (4.2 and 6.3):** One policy says monthly; the other says quarterly. They also use different terms, "administrator" and "privileged".
3. **Reviews are not happening (4.2 and 6.3):** Administrator access was last reviewed in January, about nine months ago. That misses both rules, so either version could become an audit finding as soon as it takes effect.
4. **Reporting misuse (4.3 and 6.5):** Account misuse can be a security incident, which must be reported within 2 hours. Section 6.5 only says users "should" report it "promptly".
5. **Shared accounts (6.4):** "Except where unavoidable" cannot be tested. Four shared accounts are in use, with no approved exceptions mentioned.
6. **Old ISO reference (4.4):** ISO 27001:2013 has been replaced by the 2022 edition. The "align" claim is also hard to support while reviews are overdue.
7. **Missing roles and start times (4.1, 4.2, 6.1, 6.2):** None says who must act, except that 6.3 names system owners. None says when the time limit for removal starts.
8. **Approval:** The author and the approver of both policies are the same person.

Sections 4.1 and 6.1 agree on 24 hours for termination.

### Conflicts and Untestable Requirements

Bracketed items are decisions for the policy owner. The replacements follow one principle: keep each access rule in the Access Control Policy only, and point to it from the Information Security Policy.

| Section | Current Text | Problem | Replacement Text |
|---|---|---|---|
| 4.1 and 6.2: role change | 4.1: "within 24 hours of termination or role change." 6.2: "after a role change must be removed within 3 business days." | Direct conflict. No responsible role and no start time. | **Recommend the 6.2 limit.** Full text in 6.2 below. Replace 4.1 with: "Access must be removed within the time limits in section 6 of the Access Control Policy." |
| 4.1 and 6.1: termination | "within 24 hours of termination" (both) | They agree, but do not say who acts or when the 24 hours start. | Full text in 6.1 below. |
| 4.2 and 6.3: administrator review | 4.2: "must be reviewed monthly." 6.3: "Privileged access is reviewed quarterly by system owners." | Direct conflict, and two terms for what appears to be the same access. 6.3 describes an activity and does not say "must". Neither requires a record. | **Recommend quarterly, as in 6.3.** Full text in 6.3 below. Replace 4.2 with: "Privileged access must be reviewed as set out in section 6.3 of the Access Control Policy." |
| 4.3 and 6.5: reporting | 4.3: "must be reported to the security team within 2 hours of discovery." 6.5: "Users should report suspected account misuse promptly." | Different force and different time. "Promptly" cannot be tested. 4.3 does not say who must report. | **Recommend the 4.3 limit.** 4.3: "Everyone in scope must report a suspected or confirmed security incident to the security team, through [reporting channel], within 2 hours of discovering it." 6.5: "Everyone in scope must report suspected account misuse as a security incident under section 4.3 of the Information Security Policy." |
| 4.4 | "We align with ISO 27001:2013 control A.9.2.5 for access reviews." | Old edition. "Align" is vague, and practice does not currently support it. | "The access review requirements are designed with reference to ISO/IEC 27001:2022, Annex A 5.18 (access rights)." Check this against your licensed copy, or remove 4.4. |
| 6.4 | "Shared accounts are prohibited except where unavoidable." | Nobody is named to decide what is unavoidable, and there is no record or end date. | Full text in 6.4 below. |

### Governance Gaps

Only the two sections were provided, so items marked "Not provided" may exist elsewhere in the documents.

| Item | Status | Required Fix |
|---|---|---|
| Approver | Not independent. The Compliance Manager is author and approver. | Name an authorized approver other than the author: [approver]. |
| Owner | Not provided | Name one owner for each policy. |
| Scope | Not provided | State the people and systems covered, including contractors, vendors, and service accounts. |
| Version, effective date, next review date | Not provided | Add all three to both policies. |
| Exceptions | Not provided. 6.4 allows exceptions with no route. | Name an approver and a longest duration. |
| Order of precedence | Not provided | State which policy applies if they conflict. Text is below. |
| Enforcement and compliance checks | Not provided | State how compliance is checked, and what follows if a rule is not met. |
| Legal, HR, or Privacy review | Not provided | Ask HR to confirm how termination and role changes are notified, and HR and Legal to review any discipline wording. |
| Related documents | Unchecked | Compare with the incident response plan, customer contract reporting times, access procedures, system settings, and any control descriptions. |

### Policy Text

**Information Security Policy: add to section 4**

> 4.5 If this policy and the Access Control Policy conflict on user access, the Access Control Policy applies.

**Access Control Policy, section 6: replacement**

> **6.1 Termination.** [IT role] must disable all of a person's access within 24 hours of [the last working time given by HR], and record the time of removal in [system].
>
> **6.2 Role change.**
> a. The new manager must tell [IT role] which access is no longer needed by [the effective date of the role change].
> b. [IT role] must remove that access within 3 business days of the effective date of the role change, and record the removal in [system].
>
> **6.3 Privileged access review.**
> a. System owners must review all privileged access to their systems every quarter, and record each decision in [system].
> b. A person must not review their own access. [Alternate reviewer] must review the system owner's access.
> c. [IT role] must remove access that the review rejects within [number] business days.
>
> **6.4 Shared accounts.**
> a. Shared accounts must not be used without an exception approved in writing by [approver].
> b. Each exception must name an account owner, the reason, the people who may use the account, how use is traced to a person, and an end date no more than [number] months away.
> c. The account owner must record the exception in [exception register].
>
> **6.5 Reporting misuse.** Everyone in scope must report suspected account misuse as a security incident under section 4.3 of the Information Security Policy.
>
> **Definition.** "Privileged access" means administrator access and any other access that can change [system settings, security controls, or other users' access].

**Transition plan: approve with the policies, but keep as a separate record**

| Requirement | Today | Needed Before the Effective Date | Owner | Due |
|---|---|---|---|---|
| 6.3 Privileged access review | Last done in January | Complete one full review, and schedule the next | [system owners] | [date] |
| 6.4 Shared accounts | Four in use | Remove each account, or approve a time-limited exception | [account owners] | [date] |
| 6.1 and 6.2 Access removal | Practice not provided | Confirm that both time limits are being met | [IT role] | [date] |
| 4.3 and 6.5 Reporting within 2 hours | Practice not provided | Confirm that a reporting channel exists and people know about it | [security role] | [date] |

A transition plan does not excuse missed reviews under any policy already in force. Record those as an existing gap.

### Decisions for the Policy Owner

Values described as suggestions are common starting points, not requirements.

1. **How fast must access be removed after a role change?** Recommend 3 business days, because the person still works for you and some handover is normal. The risk is that old and new access may overlap. Choose 24 hours for privileged access if that overlap is a concern.
2. **How often must privileged access be reviewed?** Recommend quarterly, as one clear minimum. Base this on risk, not on the missed reviews: keep monthly if your risk assessment, a contract, or an auditor commitment calls for it. Either choice needs a change in practice.
3. **When does the 24-hour termination limit start?** Recommend the last working time given by HR, because the official end date can be later.
4. **What happens to the four shared accounts?** Recommend removing them where individual accounts can work, and approving exceptions for the rest.
5. **Who approves shared account exceptions, and for how long?** Recommend a security leader who does not use the account. Suggestion: 6 months at most.
6. **How quickly must rejected access be removed after a review?** Suggestion: 3 business days, to match 6.2.
7. **Who approves these policies?** Recommend a senior leader with authority over security who did not write them.
8. **Should section 4.4 stay?** Recommend removing it unless readers need it. Framework mappings are easier to keep current in a separate document.
9. **Which roles, systems, and dates fill the remaining brackets?** Recommend agreeing these with IT, HR, and the system owners before approval.

This is drafting support, not legal advice.

### Recommended Next Action

The Compliance Manager should take both policies off Friday's approval, and send this comparison to an independent approver to settle the decisions above, starting with the role change limit and the privileged access review frequency.
