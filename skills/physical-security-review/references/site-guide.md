# Physical Security Guide

Use the organization's own standard when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Zones

| Zone | Examples | Who May Enter | Expected Controls |
|---|---|---|---|
| Public | Reception, shop floor | Anyone | Staff present, no open network ports, no papers in sight |
| Staff | Offices, meeting rooms | Staff and escorted visitors | Badge or key for each person, visitor log, screens locked |
| Restricted | Server room, records store, cash room, backup media | Named people with a current need | Badge for each person, log of entries, camera on the door, alarm when a door is held open, escort for everyone else |

An area takes the zone of the most sensitive thing in it.

## Access Defaults

| Topic | Default |
|---|---|
| List of people for a restricted area | Approved by the owner of the area. Reviewed every 3 months. |
| Person leaves | Badge off the same day. Keys back the same day. |
| Person changes role | Access to the old area removed within 24 hours |
| Shared PIN | Not for restricted areas. If there is no other choice, change it when anyone who knows it leaves, and at least every 3 months. |
| Master key | A list of holders, counted every 3 months. If one is missing, change the locks it opens, starting with restricted areas. |
| Door logs and footage | At least 90 days for restricted areas |
| Visitors | Name, company, host, time in, time out, and a badge that is returned |
| Cleaners and repair staff | Named people, escorted in restricted areas, or allowed in only when watched |

**Need rate** = people who can enter and need to / all people who can enter. Report badges, keys, and codes separately, because one person may hold all three.

A code that nobody can count means that the number of people who can enter is unknown. Say so. Do not add zero.

## Doors That Are Propped Open

Ask why first. Common causes are heat, a broken lock, deliveries, and smoking breaks. Fix the cause, then add an alarm for a door that is held open. In the US, OSHA requires that employees can open an exit door from the inside at all times without keys, tools, or special knowledge (29 CFR 1910.36(d)). A narrow exception covers mental health, penal, and correctional facilities with staff always on duty. Local fire codes also apply.

## Environment Defaults

| Item | Check |
|---|---|
| Battery backup (UPS) | Test yearly. Batteries usually need replacing every 3 to 5 years. |
| Generator | Test under load yearly, and run it more often as the maker says |
| Smoke detection and fire suppression | Inspect yearly, or as the fire code requires |
| Heat and water sensors | Test yearly. The alarm must reach a person at night. |

## Issue Ratings

| Rating | Meaning |
|---|---|
| Critical | People could be trapped or hurt, or sensitive equipment, media, or papers are confirmed as taken |
| High | People without a need can enter a restricted area and nobody would notice, a key or a code to it is missing or widely known, sensitive media can be taken by anyone in the building, or a claim to a customer, an auditor, or a regulator is false |
| Medium | Too many people on a list, but entries are logged and watched. Short log periods. Late tests of power or fire protection. Weak visitor records. |
| Low | Paperwork, or a gap in a public area with nothing sensitive |

- Leavers whose badges still open a restricted area rate High, even if nobody used them. Check the logs for use after the leaving date.
- A dead camera rates High if nothing else would show who entered a restricted area. Otherwise rate it Medium.
- Unencrypted backup media in an open place rates High. If you do not know whether it is encrypted, use High and add "provisional".
- A failed test of power, heat, or fire protection rates High if it covers a system that cannot be down.
- An alarm that works but reaches nobody rates the same as a failed test.
- Payment terminals with no list and no inspections rate Medium, or High if the public can reach them unwatched.
- Media or equipment that may be missing and has not been counted rates High. It becomes Critical if the loss is confirmed.
- An unknown person who was found inside is an incident. Record it, and find out what the person could reach.

## Fingerprints and Faces

Biometric readers solve shared cards and codes. They do not stop someone from following another person in. They also create a sensitive data set that cannot be changed like a password. Send the idea to `privacy-impact-assessment` first.

In Illinois, the Biometric Information Privacy Act (740 ILCS 14) asks a private organization for a public retention policy, written notice, and a signed release before it collects a fingerprint or face scan. People can sue. Section 25 exempts financial institutions that are subject to Title V of the Gramm-Leach-Bliley Act, so a bank or a credit union may be outside it. Texas and Washington have their own laws. GDPR Article 9 treats biometric data used to identify a person as a special category. Ask counsel before buying.

## Rules and Frameworks

Checked in December 2026. Ask counsel which rules apply.

| Source | What It Asks |
|---|---|
| HIPAA Security Rule, 45 CFR 164.310 | (a) facility access controls: contingency operations, facility security plan, access control and validation, and maintenance records, all "addressable". (b) workstation use. (c) workstation security. (d) device and media controls: disposal and re-use are required, and accountability and backup before moving are addressable. |
| PCI DSS v4.0.1 | 9.2.1.1 monitor entry to sensitive areas with cameras or access controls, and keep the data at least 3 months. 9.3.1.1 remove access at once when a person leaves. 9.3.2 to 9.3.4 visitors, with the log kept at least 3 months. 9.4 media. 9.5.1 payment terminals: a list, regular inspection for tampering, and staff training. |
| NIST SP 800-53 Rev. 5 | PE-2 access authorizations, PE-3 access control, PE-5 output devices, PE-6 monitoring, PE-8 visitor records, PE-9 to PE-15 power, fire, heat, and water, PE-16 delivery and removal, PE-17 alternate work site, MP-4 media storage, MP-5 media transport |
| NIST CSF 2.0 | PR.AA-06 physical access, DE.CM-02 physical monitoring, PR.IR-02 environmental threats |
| ISO/IEC 27001:2022 Annex A | A.7.1 perimeters, A.7.2 entry, A.7.4 monitoring, A.7.5 physical and environmental threats, A.7.7 clear desk and screen, A.7.9 assets off premises, A.7.10 storage media, A.7.11 utilities, A.7.14 disposal |
| SOC 2 | CC6.4 physical access, CC6.5 disposal of assets, A1.2 environmental protection when Availability is in scope |

ISO and SOC 2 references come from published guides, not the licensed text. The others were checked against the official text in December 2026.
