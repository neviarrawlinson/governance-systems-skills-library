# Inventory Guide

Use the organization's own fields and targets when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Independent Sources

| Asset Type | Sources to Compare | What They Miss |
|---|---|---|
| Laptops and desktops | Endpoint security tool, device management, HR list | Devices that are off or have no agent |
| Servers | Network scan, virtual platform, backup tool | Separate networks |
| Network and edge equipment | Scan, configuration backups, support contracts | Equipment that a provider runs |
| Cloud | Provider's organization list, bills, posture tool | Accounts opened with a personal card |
| SaaS | Single sign-on, expense records, browser or DNS logs | Free accounts |
| Software | Endpoint tool, package lists, software bills of materials | Portable programs |
| Data stores | Data discovery tool, privacy records, backup list | Exports and shared drives |
| Industrial and building equipment | Passive monitoring, maintenance records, a walk through the site | Anything not connected. Ask before you scan. An active scan can stop this equipment. |

## Fields

| Field | Why |
|---|---|
| Fixed identifier, type, and location | To match and find the asset |
| Owner, by role and name | Someone must decide and act |
| Data level and importance to the business | To set priorities |
| Internet exposure | To rank risk |
| Support end date | To plan replacement |
| Recovery time objective | To plan recovery |
| Status and last seen date | To find lost and retired assets |

## Formulas

1. **Unique entries** = entries - repeated identifiers.
2. **Not listed, all sources** = not listed in A + not listed in B - those found by both.
3. **Listed and active** = unique entries - unique entries that no source has seen in the period.
4. **All active assets found** = listed and active + not listed.
5. **Coverage** = listed and active / all active assets found.

Use the longest period given for "not seen", and name it. Sources often cover different periods, so say that coverage is an estimate.

For blank or outdated owners, divide by the same count of entries that the figure came from.

If step 3 cannot be done, report coverage for each source, use the lowest one, and say that the true figure may be lower.

Coverage is an upper limit. Assets that no source can see are not in it.

## How Often

| Activity | Default |
|---|---|
| Automatic discovery on the network | Daily |
| Act on unknown devices | Weekly |
| Check that software is still supported | Monthly |
| Full comparison with independent sources | Every six months, and quarterly for critical systems |

These follow CIS Controls v8.1, safeguards 1.1 to 1.3, 2.1, and 2.2, except the quarterly check, which is this library's addition.

## Issue Ratings

| Rating | Meaning |
|---|---|
| Critical | A missing asset is known to be compromised, or sensitive data is confirmed as lost |
| High | A missing, lost, or unsupported asset is reachable from the internet, holds sensitive data, or runs a critical service |
| High | A statement to a regulator, an auditor, or a board that the facts do not support |
| Medium | Overdue reviews, blank owners, and missing or wrong entries that distort another control or a figure that leaders use |
| Low | Errors in fields that no control uses |

## Unsupported Equipment

Equipment at the network edge, such as firewalls, routers, and VPN gateways, is a common way in once the vendor stops fixing it. Replace it, or take it off the internet. An exception needs `policy-exception-review`, an end date, and extra protection. In February 2026, CISA Binding Operational Directive 26-02 told US federal civilian agencies to find and replace such equipment. It does not bind others, but CISA encourages them to follow it.

## Rules and Frameworks

Checked in December 2026. Ask counsel which rules apply.

| Source | What It Asks |
|---|---|
| ISO/IEC 27001:2022 Annex A | A.5.9 inventory with owners, A.5.11 return of assets, A.7.14 secure disposal of equipment |
| NIST CSF 2.0 | ID.AM-01 hardware, ID.AM-02 software and services, ID.AM-04 supplier services, ID.AM-05 priorities, ID.AM-07 data, ID.AM-08 life cycle |
| NIST SP 800-53 Rev. 5 | CM-8 component inventory, CM-8(1) update at installation and removal, CM-8(3) unauthorized components, CM-12 location of information, PM-5 systems, SA-22 unsupported components |
| SOC 2 | CC6.1, which includes managing the inventory of information assets |
| PCI DSS v4.0.1 | 12.5.1 inventory of components in scope, with function. 12.5.2 confirm scope at least every 12 months and after significant change. 12.3.4 review hardware and software at least every 12 months. 6.3.2 custom software and its components. |
| New York, 23 NYCRR 500.13(a) | Written policies for a complete, accurate, documented inventory. Track owner, location, classification or sensitivity, support expiration date, and recovery time objectives. State how often it is updated and validated. In effect since November 1, 2025. |
| New York, 23 NYCRR 500.17(b) | By April 15 each year, certify material compliance for the prior calendar year, or acknowledge in writing what was not met. It is signed by the highest-ranking executive and the CISO. |
| FTC Safeguards Rule, 16 CFR 314.4(c)(2) | Identify and manage data, personnel, devices, systems, and facilities by importance |
| HIPAA Security Rule | No inventory rule by name today. The risk analysis must cover all electronic health information, which needs one. A January 2025 proposal would require an inventory and a network map, updated at least every 12 months. It is not final. |
| EU, DORA Article 8 | Identify, classify, and document ICT assets and functions. Review at least yearly. Assess legacy systems at least yearly, except in microenterprises. |
