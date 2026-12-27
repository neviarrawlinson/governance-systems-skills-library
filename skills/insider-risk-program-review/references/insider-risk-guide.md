# Insider Risk Guide

Use the organization's own method when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Three Kinds of Insider Harm

| Kind | Example | What Helps Most |
|---|---|---|
| Careless | Sends a file to the wrong person, uses a private cloud folder to work at home | Easy safe tools, clear rules, limits on sharing |
| On purpose | Copies designs before joining a competitor, deletes data after a dismissal | Fast removal of access, alerts on large copies, two people for risky steps |
| Taken over | A stolen password, or a person who is tricked or pressed by an outsider | Strong sign-in, alerts on unusual use, a safe way to ask for help |

## Rating a Gap

| Rating | Meaning |
|---|---|
| Critical | The most important data can be taken or destroyed today by someone who should no longer have access, or facts suggest that this is happening |
| High | One person could take or destroy important data and nobody would notice in time. Or people are watched, or are about to be, with no legal check. |
| Medium | A gap with another control in place, or a missing rule with no sign of harm |
| Low | Papers, wording, or a gap that does not touch important data |

Default ratings:

- A leaver or a finished contractor who still has access to important data: Critical. To other systems: High.
- Access ends later than the policy says, for more than 10% of leavers: High.
- An alert on a large copy of important data that nobody opened within 1 working day: High.
- The team with the most important data is exempt from a control that others have: High.
- Administrators share an account, or can erase their own logs: High.
- No HR or legal in the program: High if people are watched or a case is open. Otherwise Medium.
- No written procedure for looking at one person: Medium. High if it is already being done.
- Contractors with access to important data and no check or agreement: Medium.
- No way to report except to one's manager: Medium.
- No training on what to report: Medium.

If red flags about a person raise a rating to Critical, only the findings of those who investigate can lower it.

## First Steps in a Concern

1. Write down what was seen, when, and in which log. Change nothing.
2. Tell counsel and HR today. No one else, and not the person's manager, unless counsel agrees.
3. With counsel, preserve records quietly: logs, the alert, mail, cloud records, and the laptop when it comes back. Do not wipe or reissue the laptop.
4. Decide with counsel and HR when access ends. If the person leaves within days, decide today. Reduce access to the important data first. Removing it can alert the person, so preserve records before that.
5. Check what the files were. Personal, health, or customer data starts `breach-notification-assessment` at once. Trade secrets go to counsel, because the law expects quick and reasonable steps to protect them.
6. Let counsel decide on a letter to the person or to the new employer, on the return of files, and on the police.
7. If the person has made a complaint or a report, counsel must know before any step is taken against them.

## Leavers

| Step | Default |
|---|---|
| HR tells IT | On the day that notice is given, or before a dismissal meeting |
| Look at copying by leavers with access to important data | From 30 days before notice to the last day. The same for everyone in the role, written in the policy, and known to staff. |
| Access to important data | Reduced on the day of notice, if the work allows |
| All access ends | At the end of the last working day. For a dismissal, during the meeting. |
| Shared passwords and keys that the person knew | Changed within 1 working day |
| Devices and badges | Back on the last day. The laptop is kept unchanged for 30 days, or longer on hold. |
| Exit talk | Reminds the person, in a neutral way, of the duty to return files. States that they may speak to government bodies. |

The same steps apply to contractors. Someone in the business must tell HR or IT that the contract has ended.

## Watching Staff

Ask four questions before any tool is bought:

1. Which risk does it reduce, and for which data?
2. Would a smaller step do, such as limits on copying?
3. Who sees the results, for how long, and who approves a closer look at one person?
4. Which places do the people work in, and what does each require?

Screens, keystrokes, private webmail, cameras at home, and mood or attitude scores for all staff are more than most risks need. The usual answer is Redesign. Alerts on large copies of important data, for everyone who can reach it, are easier to justify.

| Place or Law | What to Check With Counsel |
|---|---|
| New York, Civil Rights Law section 52-c*2 | Written notice to new staff before watching phone, mail, or internet use, with a signed or electronic acknowledgment, and a notice posted where staff can see it |
| Connecticut, section 31-48d | Written notice before electronic monitoring. There is an exception for reasonable grounds to believe that a person breaks the law or the rights of others. |
| Delaware, Title 19 section 705 | A daily electronic notice, or one notice that the person acknowledges |
| Other US states | Consent to record calls, privacy law for staff in California, and rules on personal accounts |
| US federal | Wiretap and stored messages law. Labor law: an employer may not spy on union activity or give the impression of doing so. This covers most private workplaces, with or without a union. |
| EU and UK | A lawful reason, necessity, clear notice, and usually a DPIA. Secret watching is rarely allowed. |
| Germany | A works council, if there is one, usually has a say before a tool that can watch behavior or performance is used (Works Constitution Act, section 87(1) no. 6) |
| EU AI Act | Since February 2, 2025, AI may not infer emotions at work from biometric data, such as face, voice, or typing rhythm, except for medical or safety reasons. The Commission's guidelines say that scoring the text of messages is outside this ban. Other rules still apply to it. AI used to watch or rate staff can be high-risk, with duties from December 2, 2027. |

## Speaking to the Authorities

- SEC Rule 21F-17(a): no one may act to stop a person from speaking directly with the SEC about a possible violation, including by threatening to enforce a confidentiality agreement. Other agencies have similar rules.
- Defend Trade Secrets Act, 18 U.S.C. 1833(b): a person may disclose a trade secret in confidence to the government or a lawyer to report a suspected violation. Agreements with staff and contractors must say so, or the employer loses some remedies.
- Many safety and employment laws ban punishment for a complaint. A step that comes soon after a complaint can look like punishment, even when it is not.

## Frameworks

Checked in December 2026. If the review is more than six months later, confirm before you rely on them.

| Source | What It Says |
|---|---|
| CISA, Insider Threat Mitigation Guide | Updated in September 2026. Four steps: define, detect and identify, assess, and manage. A team from several departments. |
| CERT (Carnegie Mellon), Common Sense Guide, seventh edition (2022) | 22 practices, including know your critical assets, a formal program, fair handling of problems at work, a full leaver procedure, and positive incentives |
| NIST SP 800-53 Rev. 5 | PM-12 insider threat program with a cross-discipline team, PS-3 screening, PS-4 termination, PS-5 transfer, PS-7 external personnel, AC-2(13) accounts of high-risk individuals, AT-2(2) training on insider threat, IR-4(6) and IR-4(7) insider incidents, SI-4(19) risk for individuals |
| NIST CSF 2.0 | GV.RR-04 cybersecurity in human resources practices, DE.CM-03 personnel activity is monitored, PR.AA-05 access permissions |
| ISO/IEC 27001:2022 Annex A | A.6.1 screening, A.6.4 disciplinary process, A.6.5 after employment ends, A.8.12 data leakage prevention, A.8.16 monitoring |
| SOC 2 | CC1.4 and CC1.5 people and accountability, CC6.2 and CC6.3 access removal, CC7.2 monitoring |
| US cleared contractors, 32 CFR Part 117 | A formal program with a named senior official (117.7), training for the program team, and training for cleared staff before access and each year (117.12). DCSA explained this in a letter of May 20, 2026. |

If you cannot confirm a line that is out of date, use it as a question for counsel and not as a fact.

A claim to follow NIST needs at least a program that is running and a team from several departments, because PM-12 says so.

ISO, SOC 2, and works council lines come from published guides, not the licensed or official text. The CISA, state law, SEC, and AI Act lines come from published pages and summaries. NIST references were checked against NIST's published catalogs.
