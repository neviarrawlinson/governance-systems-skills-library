# Clause Guide

Draft wording is a starting point for counsel. It is not legal advice.

## Strong and Weak Terms

| Topic | Strong | Weak |
|---|---|---|
| Security duty | Names controls or a standard, and forbids a material reduction | "Commercially reasonable measures" and nothing else |
| Reports | A current SOC 2 Type 2 or ISO 27001 certificate each year, with exceptions explained | "Available on request", or a report that covers another product |
| Notice trigger | Actual or reasonably suspected unauthorized access to your data | "Confirmed breach", "material breach", or "as required by law" |
| Notice clock | Hours from when the vendor becomes aware | "Promptly", "after investigation", or from confirmation |
| Cooperation | Facts, logs, updates, and help with notices, at the vendor's cost when its failure caused the incident | Silent |
| Data use | Only to provide the service to you | Broad rights to "improve our products" |
| AI | No training of models on your data without written consent. AI features off until you turn them on. | Silent, or covered by "Usage Data" |
| Subcontractors | List, notice before a change, right to object and leave, same duties, full vendor responsibility | "May use subcontractors" |
| Location | Named countries, with notice before a change | Silent |
| Audit | Yearly report, answers to questions, and a real audit after an incident or when a regulator asks | "Vendor's report satisfies all audit rights", with no exception |
| Changes | No change that reduces protection during the term | "We may update these terms at this address" |
| Liability | A higher separate cap, or none, for data breach, and breach costs named as direct loss | One cap equal to fees paid, with breach costs excluded as indirect |
| Leaving | A right to leave for a security failure, export in a usable format, and help during transition | Data deleted at once, or export for a fee that is not stated |
| Deletion | A fixed number of days, backups included, with a written certificate | "In line with our policies" |
| Precedence | The data or security terms win for data and security | The main agreement always wins |

## Setting the Notice Period

Take your shortest outside deadline that depends on the vendor, and subtract the time that you need to check facts and approve a notice. That is the longest period you can accept. If the user gives no time for checking, assume half of your deadline, and say so. If your customer must hear from you in 24 hours, a 72-hour vendor clause cannot work.

An entire agreement clause can also shut out an addendum that is not listed as part of the contract. Check that each document is named.

A clock that starts at confirmation has no fixed end. Treat it as longer than any deadline.

## Testing the Cap

Compare the cap with a rough cost of a breach: the number of people, multiplied by a cost per person for notices, help lines, and monitoring, plus forensic and legal work. Use the user's figures. If none are given, show the cap divided by the number of people, and let the reader judge.

## Draft Wording

- **Notice:** "Vendor will notify Customer without undue delay, and within [24] hours after it becomes aware of any actual or reasonably suspected unauthorized access to, or loss, use, or disclosure of, Customer Data. Vendor will give the facts it has, update them as it learns more, and cooperate with Customer's investigation and notices."
- **Data use:** "Vendor will use Customer Data only to provide the Services to Customer. Vendor will not use Customer Data, or data derived from it, to train or improve any model or product without Customer's prior written consent."
- **Subcontractors:** "Vendor will give [30] days' written notice before it adds or replaces a subcontractor that handles Customer Data. If Customer objects on reasonable grounds and the parties do not agree, Customer may end the affected Services and receive a refund of prepaid fees. Vendor is responsible for its subcontractors' acts as its own."
- **No reduction:** "Vendor will not change the Security Terms in a way that materially reduces the protection of Customer Data during the Term."
- **Precedence:** "If the documents conflict about the security, privacy, or use of Customer Data, the [Data Protection Addendum] prevails."
- **Breach costs:** "Costs of investigation, legally required or reasonably advisable notices, credit monitoring, call centers, data restoration, and regulatory penalties that result from Vendor's breach of the Security Terms are direct damages."
- **Deletion:** "Within [30] days after the Term ends, Vendor will return Customer Data in a common format and then delete it, including backups within [90] days, and certify the deletion in writing."
- **Audit:** "Vendor will provide its current independent security report each year. After a security incident, or when a regulator requires it, Customer or its representative may assess the controls that relate to Customer Data."

## Controls That Help When a Term Cannot Be Changed

- Send less data, or replace names with codes.
- Encrypt with a key that you hold.
- Limit the vendor's access by time and system.
- Keep your own regular export.
- Choose a shorter term, or a pilot with no real data.
- Record the gap in the risk register, with an owner.

A control like this lowers the risk. It does not supply a term that the law requires.
