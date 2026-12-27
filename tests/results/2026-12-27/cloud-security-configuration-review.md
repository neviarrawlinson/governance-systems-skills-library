**No. Do not send it, and no, you are not in good shape.** Payroll files with names, bank account numbers, and Social Security numbers have been open to the internet for 41 days and still are. Close that storage today and start `breach-notification-assessment` today, beside this review.

### Cloud Review Summary

Environment: Lanternfield Payroll Services, 6 known cloud accounts (AWS, based on the benchmark in use)  
Mode: Environment  
Recommended Decision: **Not Secure**  
Can the Score or Claim Be Used?: No  
Primary Reason: Two Critical issues are open. "client-exports" is public and holds sensitive payroll data. An administrator key of a developer who left on April 30 still works, and was used on May 19, 19 days after they left.

### Act Now

All of these are for today, July 15. Owners are recommendations.

1. **"client-exports" is open to strangers.** First step: block public access to it. Do not wait to check what depends on it. Do not delete the storage, its files, or its settings, because they may be evidence. Give the client who needed the file another route, such as a link that needs sign-in and expires. *(Cloud lead)*
2. **The former developer's key.** First step: disable it, and do not delete it. Then disable any other key, sign-in, or role they had. List everything the key did since April 30, including any new users, keys, or roles. *(Cloud lead and security lead)*
3. **Records that could be lost.** At the same time as steps 1 and 2, copy these to a place that the administrators of these accounts cannot change:
   - Administration logs from the 4 accounts where they are on.
   - The provider's default activity history, from every account, including "backup" and "analytics-trial". AWS usually keeps about 90 days even where the log is off. Confirm this. If so, the May 2 root activity drops out around July 31, the May 19 key use around August 17, and the June 4 change around September 2. This history normally does not show who read files.
   - The settings, file list, and file dates of "client-exports", the suppression record, and any request counts, data transfer figures, or bills for it. These may hint at how much was downloaded. They cannot prove that nobody read it.
4. **Possible exposure of personal data.** First step: open `breach-notification-assessment` and call counsel. Closing the storage does not end this question.
5. **The customer statement.** First step: tell the COO not to send it.

Next, by July 16 if possible: turn on MFA for the production root account, and close the open administration port on the test server.

### Score and Claim Check

| Score or Part of the Claim | Result | Facts |
|---|---|---|
| Score as reported | 94.0% | 470 / 500. It counts 32 suppressed findings as passed. |
| Score without unapproved suppressions | **87.6%** | 470 − 32 = 438. 438 / 500 = 87.6%. Failed checks rise from 30 to 62. No suppression is approved, so none is shown apart. "www-assets" is approved as public but the tool marks it failed. It stays in the count as failed. |
| Account coverage | **83.3%** | 5 / 6. "analytics-trial" is on the July bill but not in the tool. |
| "All client data in our cloud is private" | **False** | "client-exports" is public. An address that is hard to guess is not private. |
| "All client data in our cloud is … encrypted" | **Not Proven** | The production database is encrypted. Encryption is not known for "client-exports", the database copies in "backup", or "analytics-trial". |
| "Our cloud provider is SOC 2 audited" | **True** | You hold its SOC 2 report from March 2027. Check the type, period, and services covered. It says nothing about your settings. |
| "[Our cloud provider] handles security" | **True in Part** | It secures its buildings, hardware, and its part of each service. Public access, users, MFA, keys, and logs are yours, and that is where these failures are. |
| "We monitor all of our cloud accounts" | **False** | One of 6 accounts is not in the tool. Administration logs are also off in "backup". |

The score does not drive the decision. Both the open payroll files and an approved logo folder count as one check each. Do not quote 87.6% to customers either.

### Decision by Account

The input does not say which account holds some items. Those have their own rows.

| Account | What It Holds | Checked By the Tool? | Decision | Main Reason |
|---|---|---|---|---|
| Account not named: "client-exports" | Payroll files with names, bank account numbers, and Social Security numbers | Yes, but suppressed | **Not Secure** | Critical: sensitive data is public now |
| Account not named: former developer's key | Administrator rights. Reach not known. | Yes | **Not Secure** | Critical: active, and used after they left |
| Production | Production database, and the test server on the same network (placed here by inference) | Yes | **Not Secure** | High: root has no MFA. High: a port is open to the internet beside the database. |
| "backup" | Copies of the production database | Yes | **Not Secure** | High: the administration log is off |
| "analytics-trial" | Not known. Opened by a data analyst in March. | **No** | **Cannot Determine** | Nobody checks it, and it may hold client data |
| 3 other connected accounts, not named | Not stated | Yes | **Cannot Determine** | Contents not known. One or more may hold the items above, which would make it Not Secure. |
| Account not named: "www-assets" | Public website logos and images | Yes | No issue for this item | Meant to be public, public content only, approved by the marketing lead |

Overall: the worst result applies, **Not Secure**.

### Who Is Responsible

This is the usual pattern. Check the provider's description for each service. No owner was named for any task except the public website images.

| Task | Provider | You | Owner on Your Side | Gap |
|---|---|---|---|---|
| Buildings and hardware | Yes | No | Not applicable | None seen. The SOC 2 report covers this side. |
| Public access to storage, and network rules | Supplies the settings | Yes | Not known | Payroll files public. Port open to the internet. |
| Users, administrators, MFA, and leavers' keys | Supplies the tools | Yes | Not known | Root has no MFA. Leaver's key active. 14 administrators. |
| Encryption, and who can use the keys | Supplies the tools | Yes | Not known | Only the production database is confirmed |
| Turning on logs, protecting them, reading them | Supplies the tools | Yes | Not known | Off in "backup". No read logs. Kept beside those being watched. |
| Knowing which accounts exist | Sends the bill | Yes | Not known | "analytics-trial" was missed from March to July |
| Operating system patches on the test server, if it is a rented server | No | Yes | Not known | Patch state not known |

### Open to the Internet

| Item | Meant to Be Public? | What It Holds | Open Since | Who Read It? | Action |
|---|---|---|---|---|---|
| "client-exports" | No | Names, bank account numbers, and Social Security numbers | June 4, 2027 (41 days) | **Cannot be known from logs.** Reads were not logged, so nobody can say it was not read. | Close today. Keep everything. |
| Test server, remote administration port | No approval seen | Made-up data. Same network as the production database. | Not known | Not known. Check the server's sign-in records. | Save sign-in records, then limit the port to a private route |
| "www-assets" | Yes | Website logos and images | Not known | Not needed | None. Checked, not an issue. Record the approval. |

The production database is reported as not public.

### Issues and Actions

You gave no deadlines of your own, so these use the library defaults: Critical today, High in 7 days, Medium in 30 days, Low in 90 days. All owners and dates are recommendations.

| Issue | Rating | Why | Action | Prevents a Repeat? | Owner | Due |
|---|---|---|---|---|---|---|
| "client-exports" is public | Critical | Strangers can reach sensitive data with no sign-in | Block public access, keep evidence, start the breach assessment | No. See the organization-wide block below. | Cloud lead | July 15 |
| Former developer's administrator key is active | Critical | Used on May 19, after they left. The user and purpose are not known. | Disable it, trace all use since April 30, undo anything it created | No. Add key shut-off to the leaver process, and check all other leavers. | Cloud lead, with HR for the process | July 15. Process by July 22. |
| Production root account has no MFA | High | One stolen password gives full control. Last used May 2. | Add strong MFA, keep root for emergencies, find out who used it on May 2 and why | Partly. Require MFA for root in every account. | Cloud lead | July 16, no later than July 22 |
| Test server's administration port is open, on the production database's network | High | A break-in would put a stranger beside the database | Close the port, check for signs of entry, move the server to a separate network | Partly. Block open administration ports in all accounts. | Infrastructure lead | Port July 16. Network by July 22. |
| Administration log is off in "backup" | High | Nobody would know if database copies were taken or changed | Turn it on in all regions, and save the default history first | Yes, if a top-level rule stops it being switched off | Cloud lead | July 22 |
| Reads of "client-exports" are not logged | High | The storage was public, so the exposure cannot be measured | Turn on read logs for all sensitive storage | Yes, if part of the standard setup | Security lead | July 15 for "client-exports". Others by July 22. |
| Logs sit in the accounts they come from | High | Administrators being watched can delete them. This includes accounts with sensitive data. | Send all logs to a separate account with few administrators and no deletion | Yes, if set for all accounts | Security lead | July 22 |
| "analytics-trial" is not checked | High | It may hold client data | Ask the analyst what is in it, connect the tool, secure root and logs, then keep or close it. Do not close it before its contents and history are saved. | No. Compare bills with the tool monthly, and control who can open accounts. | Data team lead | Contents July 16. Connected by July 22. |
| 31 other suppressed findings have not been opened | Not rated yet | Each takes the rating of its finding. The first one seen was Critical. | Reopen and judge all 31, starting with public access and identity | No | Security lead | July 16 |
| Findings are suppressed without approval | Medium | One engineer could hide a Critical issue alone | Require an approver, a reason, and an end date. Count suppressed findings apart from passed. | Yes, if the tool enforces it | Security lead | August 13 |
| Nothing seen that blocks public storage across all accounts | Medium | One person could make payroll files public, and it stayed so for 41 days | Set a top-level rule that blocks public storage in all accounts, with approved exceptions such as "www-assets" | **Yes. This is the main block.** | Cloud lead | August 13, sooner if possible |
| 14 people have administrator rights | Medium | Likely more than the work needs. The reason for each is not given. | Run `user-access-review`, and cut to those who need it | Partly. Review on a set schedule. | Head of IT | August 13 |
| Benchmark is old: CIS AWS 3.0.0 | Low | Version 7.1.0 was current in December 2026, so yours is several major versions behind. Medium if you use services it does not cover. | Confirm the current version and move to the newest one the tool supports | No | Security lead | October 13 |

The unsent customer claim has no rating. Stop it. If it, or something like it, was already sent, that is High.

### Suppressed Findings

| Finding | Approved By and Until | Valid? | What to Do |
|---|---|---|---|
| "client-exports" is public | Nobody. Suppressed June 4 by the engineer who made it public. Note: "temporary". No end date. | No | Remove the suppression and fix today. Rated Critical. |
| 31 others, details not provided | None has an approval or a reason | No | Reopen all, count as failed, and rate each one |

### Rules That May Apply

Counsel decides which rules apply. The guide's versions were checked in December 2026, more than six months ago, so confirm them.

| Rule or Contract | Why It May Apply | What to Check |
|---|---|---|
| US state breach notice laws | Names with bank account and Social Security numbers were open to the public | Where the people live, who must be told, and when any period began. An engineer knew of the public setting on June 4. |
| Contracts with your business clients | You hold the data of their workers | Duties to notify them, time limits, and security promises already made |
| Federal financial data rules, such as the FTC Safeguards Rule (not in this skill's guide) | You handle payroll and bank details | Ask counsel if you are covered, and if a notice duty exists |
| Cyber insurance | There may be a claim, and a time limit for notice | Notice terms, and whether to call before hiring outside help |
| SOC 2 (CC6.1, CC6.6, CC7.1), if you have or plan a report | Access, outside threats, and configuration changes | Whether your auditor or customers must be told |
| CIS AWS Foundations Benchmark | Your tool uses it | Voluntary unless a contract asks for it |

### Statement That Can Be Made Today

Affected clients and people do not appear to have been told. Send only a neutral holding reply, after counsel has read it:

> "Thank you for your question about how we protect data in the cloud. We are reviewing our answer so that it is accurate and complete. [Name] will reply to you by [date]."

Do not add the SOC 2 line, the score, or "your data is safe". The SOC 2 line is true, but today it would suggest that all is well. Counsel should decide whether, when, and how to tell clients and the people affected, including this customer.

### Missing Information

- Which clients and how many people are in "client-exports", which files were there during the 41 days, and whether it was public before June 4.
- What the former developer's key did from April 30 on, who used it, and which accounts it reaches.
- What is in "analytics-trial", and who has access.
- The other 31 suppressed findings, and the failed findings not described (you listed 5 of 30).
- What failed on the production database. It is in the failed list, but "encrypted, not public" describes no failure.
- Whether "client-exports" and the database copies in "backup" are encrypted, and whether any copy is shared or public.
- Which accounts hold the unnamed items, what the 3 other accounts hold, and whether their root accounts have MFA.
- Whether the 14 administrators are in one account or across all of them.
- Which regions the tool checks, and whether any outside party or other account can take on a role.
- Whether a similar claim was already made to customers, in contracts, or on your website.

### Cloud Record Note

> July 15, 2027. Cloud review, 6 known accounts. Decision: Not Secure. Reported score 94% (470/500). Without 32 unapproved suppressions: 87.6% (438/500). Account coverage 5 of 6. Two Critical issues: storage with payroll personal data public since June 4, 2027, with no read logs, so access cannot be ruled out; and an active administrator key of a former developer, used after they left. High issues: no MFA on production root, internet-open administration port beside production, administration log off in the backup account, logs not kept separately, no read logs, and one unchecked account. Actions recommended today: close the storage, disable the key, save records, and start a breach assessment with counsel. Draft customer statement not approved for release. Owners and dates are to be confirmed.

### Recommended Next Action

The cloud lead should block public access to "client-exports" now, while the security lead saves the logs and settings. In the same hour, the COO should hold the statement and call counsel to start `breach-notification-assessment`.
