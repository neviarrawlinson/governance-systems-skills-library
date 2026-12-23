### Audit Request Summary

Request Type: Population, then Sample  
Likely Control Area: Logical access: user termination and access removal (deprovisioning)  
Audit Period: January 1 through June 30 (year: Not provided; confirm it so exports use the right dates)  
Primary Evidence Owner: HR for the population; IT / Identity and Access Management for removal evidence (recommended)

**Main points**

- **The July 15 user listing is not enough.** It shows who had access on that date, not when access was removed. A user removed 60 days late would look the same as one removed on time. Use it only as supporting evidence.
- **Send the population first.** Removal evidence cannot be finalized until a sample is selected from it.
- **Confirm the systems now.** "Key financial systems" does not define a scope.

### What the Auditor Is Asking For

The auditor wants to know whether people who left lost their system access on time. There are two parts:

1. **Population:** a complete list of everyone terminated from January 1 through June 30.
2. **Sample evidence:** for each person selected, proof of when they left and when access was removed from each in-scope system.

Your policy sets the test: access must be removed within 1 business day. The evidence therefore needs both dates, and times where available.

### Evidence Checklist

Owners are recommendations to confirm.

| Evidence Item | Purpose | Owner | Quality Check |
|---|---|---|---|
| **Phase 1: send now** | | | |
| HR termination export, January 1 to June 30 | Provides the population | HR | Shows employee ID, worker type, termination date, and date HR entered it. Generated directly from the HR system, unedited. |
| Export parameters and record count | Shows the population is complete and accurate | HR | Shows system name, filters, date range, run date, who ran it, and a total that matches the file. |
| Contractor and other non-employee terminations, if not in the HR system | Closes a common population gap | HR, Procurement, or contractor manager | Same period. If excluded, the reason is stated and agreed with the auditor. |
| Access removal policy | Provides the 1-business-day standard | Policy owner / GRC | The version in effect during the period, with approval and effective dates. |
| Confirmed in-scope system list | Defines where removal must be proven | GRC, with Finance and IT | Agreed with the auditor in writing, with an owner for each system. |
| **Phase 2: after sample selection** | | | |
| HR termination record per sampled user | Starts the clock | HR | Shows effective date and time and the notification date. Hides unrelated personal data. |
| Offboarding ticket per sampled user | Shows the request, who acted, and completion | IT service desk | User, systems, requester, performer, and timestamps match the other records. |
| Account disable or removal log per sampled user, per system | Primary proof of timeliness | IT / each system administrator | System-generated. Shows user, action, performer, date, time, and time zone. |
| Access history for sampled users | Shows which in-scope systems each person could use | IT / system administrators | Confirms "no access" with evidence instead of leaving a blank. |
| July 15 user listing | Supports that access was still removed on that date | IT | Labeled as a July 15 point-in-time listing. Not presented as proof of timeliness. |
| Timeliness worksheet | Compares termination and removal for each sample | GRC | Business days, weekends, and holidays calculated consistently. Late items flagged. |
| Exception records, if any | Explains late or missed removals | IT and control owner | Shows cause, removal date, any account use after termination, remediation, and approval. |

**Gaps to resolve before submission**

| Gap | Type | Why it matters |
|---|---|---|
| In-scope systems: Not provided | Blocker for Phase 2 | Evidence may miss a system or cover the wrong ones. |
| Sample: Not provided | Blocker for Phase 2 | The auditor should select it from the full population. Do not choose it internally unless the auditor agrees. |
| Proof of removal date: not in the proposed listing | Blocker for Phase 2 | Timeliness cannot be tested without it. |
| Availability of January to June logs: Not provided | Potential blocker | Older logs may expire. Preserve them now. |
| Exceptions and remediation: Not provided | Must be known before Phase 2 is sent | Late removals should be disclosed with context, not left for the auditor to find. |
| Labels and file names | Minor | Clear labels reduce follow-up questions. |

### Clarifying Questions

**For the auditor**

1. Which applications, databases, and supporting platforms are "key financial systems"?
2. Should the population include contractors, temporary staff, interns, and internal transfers, or employees only?
3. Will you select the sample from our population? What is the expected size and date?
4. Do you need to observe the HR export, or are parameters and record counts enough?
5. Will you test against our policy standard of 1 business day?
6. Are network or single sign-on disablement records sufficient, or is removal needed in each application?

**For HR**

1. Does the HR system include every worker type? If not, where are the others recorded?
2. Were any terminations entered late, backdated, or reversed?
3. How and when is IT notified?

**For IT**

1. Which systems log the date, time, and performer of account removal, and how long are logs kept?
2. Is removal automated or manual in each system?
3. Can any in-scope system be accessed without single sign-on?
4. Are there known late removals in the period?

**For the policy owner**

1. Does the 1 business day run from the termination time, the last working day, or HR's notice to IT?

### Evidence Collection Message

**To HR**

> Subject: Audit request: terminated user population, January 1 to June 30
>
> Hello,
>
> The auditor has requested a list of all users terminated from January 1 through June 30. Please send:
>
> - A direct export from the HR system with employee ID, worker type, termination date, and date entered
> - A screenshot or report page showing the filters, date range, run date, and record count
> - Confirmation of whether contractors and temporary staff are included
>
> Please do not edit the export, and leave out fields such as Social Security number, pay, and termination reason. Please reply by [date].
>
> Thank you,
> [Name]

**To IT**

> Subject: Audit request: evidence of access removal, January 1 to June 30
>
> Hello,
>
> The auditor will test whether terminated users lost access within 1 business day. The July 15 user listing is useful support, but it does not show when access was removed.
>
> Please do two things now:
>
> - Preserve account disable and removal logs and offboarding tickets for January 1 through early July, so late-June terminations are covered
> - Tell me which financial systems record the removal date, time, and performer, and flag any that do not
>
> Once the auditor selects a sample, I will send the names and ask for the ticket and removal log for each user and system. If a removal was late or a record is missing, please tell me and do not recreate or alter records. Please reply by [date].
>
> Thank you,
> [Name]

### Submission Note

**Phase 1: draft, to send once the items are collected and checked**

> Attached is the population of users terminated from January 1 through June 30, [year], exported from [HR system] on [date] by [name or role]. It contains [number] records. The export parameters and our access removal policy, which requires removal within 1 business day, are included.
>
> [State whether contractors are included.] Please confirm the systems in scope as "key financial systems" and send your sample selection. We will then provide termination records, tickets, and system removal logs for each selected user.

**Phase 2: draft, to send after sample evidence is reviewed**

> Attached is access removal evidence for the [number] users selected on [date]. For each user, we provide the HR termination record, the offboarding ticket, and the removal log for each in-scope system. The worksheet compares the termination and removal dates with our 1-business-day policy.
>
> The July 15 user listing is included as supporting evidence of access status on that date only. Exceptions identified: [none / list with cause and remediation].

**Next step:** send the HR and IT messages and ask the auditor to confirm the systems. Do not submit the July 15 listing by itself.
