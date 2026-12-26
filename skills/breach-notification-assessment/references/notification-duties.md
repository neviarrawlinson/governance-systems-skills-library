# Notification Duties

Checked in December 2026. This is a starting list, not a complete one. Laws and contracts change, and whether a duty applies depends on the organization. Counsel confirms every row that is used.

## Common Duties

| Duty | Applies To | Trigger | Clock Starts | Deadline |
|---|---|---|---|---|
| GDPR Article 33, regulator | Controllers | Personal data breach, unless it is unlikely to result in a risk to people | The controller becomes aware | Without undue delay, and where feasible within 72 hours. Give reasons if later. Details may follow in phases. |
| GDPR Article 33(2), controller | Processors | Any personal data breach | The processor becomes aware | Without undue delay |
| GDPR Article 34, people | Controllers | Likely high risk to people | The controller becomes aware | Without undue delay |
| HIPAA, 45 CFR 164.404, people | Covered entities | Breach of unsecured protected health information | Known, or would have been known with reasonable diligence | Without unreasonable delay, and within 60 calendar days |
| HIPAA, 164.406, media | Covered entities | More than 500 residents of one state or jurisdiction | Same | Same |
| HIPAA, 164.408, HHS | Covered entities | Any breach | Same | 500 or more people: at the same time as notice to people. Fewer: within 60 days after the calendar year ends. |
| HIPAA, 164.410, covered entity | Business associates | Same | Known to the business associate, or would have been known with reasonable diligence | Without unreasonable delay, and within 60 calendar days |
| SEC Form 8-K, Item 1.05 | US public companies | A cybersecurity incident that the company determines is material | The materiality determination, which must be made without unreasonable delay | 4 business days |
| SEC Regulation S-P | Broker-dealers, funding portals, investment companies, registered advisers, transfer agents | Unauthorized access to sensitive customer information, unless an investigation finds that substantial harm is not reasonably likely | Awareness that access occurred or is reasonably likely | People: 30 days. Service providers tell the firm within 72 hours. |
| FTC Safeguards Rule, 16 CFR 314.4(j) | Non-bank financial institutions under FTC authority | Unencrypted information of 500 or more consumers acquired without authorization | Discovery, by any employee, officer, or agent other than the person who caused it | FTC: 30 days |
| Bank regulators, such as 12 CFR 304.23 | Banking organizations | An incident that materially disrupts, or is reasonably likely to disrupt, services or operations | The bank's determination | 36 hours |
| Bank service providers, such as 12 CFR 304.24 | Service providers to banks | Disruption of covered services for 4 or more hours, or reasonably likely | The provider's determination | As soon as possible |
| New York DFS, 23 NYCRR 500.17 | DFS covered entities | A reportable cybersecurity incident, including at a service provider | The determination that it occurred | 72 hours. An extortion payment: 24 hours, and a written explanation within 30 days. |
| New York General Business Law 899-aa | Owners of New York residents' private information | Unauthorized access or acquisition | Discovery | People: 30 days. The attorney general and state agencies are also notified. A HIPAA covered entity that must notify HHS also tells the attorney general within 5 business days of doing so. |
| New York 899-aa(3) | Holders of data for an owner | Same | Discovery | Owner: immediately, and within 30 days |
| California Civil Code 1798.82 | Owners of California residents' personal information | Acquisition of unencrypted data, or encrypted data with its key | Discovery or notification of the breach | People: 30 calendar days, with exceptions for law enforcement needs and for finding the scope and restoring the system. More than 500 residents: attorney general within 15 calendar days of notifying people. |
| California 1798.82(b) | Holders of data for an owner | Same | Discovery | Owner: immediately |

Every US state has its own breach law. Residence of the affected person usually decides which one applies, not the location of the company. List each state with affected residents and send the list to counsel. Some states set 30, 45, or 60 days, and others set no number.

## Duties That Are Often Missed

- Client contracts, which may use 24, 48, or 72 hours, and may start at suspicion
- Cyber insurance, where late notice can affect coverage and the insurer may need to approve vendors
- Payment card agreements, when card data is involved
- Consumer reporting agencies, above a set number of people in many states. In New York it is more than 5,000 residents.
- Sector and country rules, such as NIS2 and DORA in the EU, which can require a first notice within hours or a day
- Employees' data, which is covered by the same laws as customers' data in many places

## HIPAA Low Probability Test

An impermissible use or disclosure is presumed to be a breach. The organization can rebut this only with a documented assessment of at least four factors:

1. The nature and extent of the information, including how easily people could be identified
2. Who used it or received it
3. Whether it was actually acquired or viewed
4. How far the risk has been reduced

The organization carries the burden of proof. Ransomware on a system that holds health information needs this assessment too.

## Law Enforcement Delay

| Rule | What It Needs |
|---|---|
| HIPAA, 164.412 | A written statement that sets the period. A verbal statement must be documented, and allows at most 30 days. |
| SEC Item 1.05 | A written determination by the US Attorney General, sent to the SEC. A request from local police or an FBI field office is not that. |
| GDPR | It has no fixed pause for the regulator's notice. Ask counsel. |
| Contracts and insurance | Only what the contract says. |
| State laws | Most allow a delay for a law enforcement need. Get it in writing. |

A general request to "keep this quiet" is not clearly a request to delay notices. Ask the agency to put its request and the period in writing.

A delay applies only to the duties whose own rule allows it. It does not pause a client contract.

## Pending Changes: Do Not Apply as Law

- **CIRCIA:** This US law will require critical infrastructure entities to report covered incidents to CISA within 72 hours, and ransom payments within 24 hours. The final rule went to White House review in October 2026. It was not published as of mid-December 2026. The duty starts when the rule takes effect. Check its status.
- **EU Digital Omnibus:** The Council's October 2026 position would limit regulator notices to high risk breaches and allow 96 hours. It is not law. Use 72 hours and the current threshold.
- **SEC Item 1.05:** The SEC took comments on its disclosure rules in 2026, and some asked it to remove this item. It was still in force in late 2026.

## Counting Rules

- Count from the day after the start date for a deadline in days. Counsel confirms the rule for each law.
- Hours run through nights and weekends.
- Show the arithmetic, such as "October 22 plus 30 calendar days is November 21".

## Where These Were Checked

The federal rules, New York law, California Civil Code, GDPR, and SEC form were checked against published text of the rules in December 2026. For CIRCIA, no final rule was found in the Federal Register, and the White House review comes from news summaries. The Council's EU position was confirmed in its published text for the high risk threshold. The 96 hours come from legal summaries.

## Control References

| Source | Reference |
|---|---|
| NIST CSF 2.0 | RS.CO-02 stakeholders are notified of incidents, GV.OC-03 legal requirements |
| NIST SP 800-53 Rev. 5 | IR-6 incident reporting, IR-8 incident response plan |
| ISO 27001:2022 | A.5.5 contact with authorities, A.5.24 and A.5.26 incident response, A.5.34 privacy |
| SOC 2 | CC7.4 incident response, CC2.3 external communication, and P6 criteria when Privacy is in scope |
