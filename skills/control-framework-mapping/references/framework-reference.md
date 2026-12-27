# Framework Reference

Short labels for common control themes. These are paraphrased topics, not the official requirement text. Confirm the wording in the source framework before using a mapping in an audit.

Editions: SOC 2 Trust Services Criteria (2017, with 2022 points of focus), ISO/IEC 27001:2022 Annex A, NIST CSF 2.0, NIST SP 800-53 Rev. 5 (Release 5.2.0), COBIT 2019. Check whether a newer edition applies.

## Common Control Themes

Requirements in the same row share a theme. They are not equivalent, so rate each one separately.

| Theme | SOC 2 | ISO 27001:2022 | NIST CSF 2.0 | NIST SP 800-53 | COBIT 2019 |
|---|---|---|---|---|---|
| Policies set and maintained | CC5.3 | A.5.1 | GV.PO-01, GV.PO-02 | "-1" control in each family | APO01 |
| Roles and accountability | CC1.3, CC1.5 | A.5.2, A.5.4 | GV.RR-02 | PM-2, PS-9 | APO01 |
| Risk assessment | CC3.2 | Clauses 6.1.2, 8.2 | ID.RA-05, ID.RA-06 | RA-3 | APO12 |
| User registration and identities | CC6.2 | A.5.16 | PR.AA-01 | AC-2, IA-4 | DSS05 |
| Granting, reviewing, and removing access | CC6.2, CC6.3 | A.5.18 | PR.AA-05 | AC-2 | DSS05, DSS06 |
| Least privilege and privileged access | CC6.1, CC6.3 | A.8.2, A.5.15 | PR.AA-05 | AC-6 | DSS05 |
| Segregation of duties | CC6.3, CC5.1 | A.5.3 | PR.AA-05 | AC-5 | DSS06 |
| Authentication | CC6.1 | A.5.17, A.8.5 | PR.AA-03 | IA-2, IA-5 | DSS05 |
| Change management | CC8.1 | A.8.32 | ID.RA-07, PR.PS-01 | CM-3, CM-4 | BAI06, BAI07 |
| Restricting who can change production | CC6.1, CC8.1 | A.8.31, A.8.4 | PR.AA-05 | CM-5 | BAI06, DSS05 |
| Configuration management | CC7.1 | A.8.9 | PR.PS-01 | CM-2, CM-6 | BAI10 |
| Vulnerability management | CC7.1 | A.8.8 | ID.RA-01 | RA-5, SI-2 | DSS05 |
| Logging | CC7.2 | A.8.15 | PR.PS-04 | AU-2, AU-12 | DSS05 |
| Monitoring for anomalies | CC7.2 | A.8.16 | DE.CM-01, DE.CM-03, DE.CM-09 | SI-4, AU-6 | DSS05 |
| Evaluating events | CC7.3 | A.5.25 | DE.AE-02, RS.MA-02 | IR-4 | DSS02 |
| Incident response | CC7.4 | A.5.24, A.5.26 | RS.MA-01 | IR-4, IR-8 | DSS02 |
| Incident response exercises | CC7.4, CC7.5 | A.5.24, A.5.27 | ID.IM-02, ID.IM-04 | IR-3, CP-4 | DSS02, DSS04 |
| Notifying outside parties of incidents | CC7.4, CC2.3 | A.5.5, A.5.26 | RS.CO-02 | IR-6 | DSS02, MEA03 |
| Learning from incidents | CC7.5 | A.5.27 | ID.IM-03 | IR-4 | DSS03 |
| Backup | A1.2 | A.8.13 | PR.DS-11 | CP-9 | DSS04 |
| Recovery testing | A1.3 | A.5.30 | ID.IM-02 | CP-4 | DSS04 |
| Continuity and recovery plans | CC9.1, CC7.5 | A.5.29, A.5.30 | ID.IM-04 | CP-2 | DSS04 |
| Vendor risk | CC9.2 | A.5.19, A.5.20, A.5.22 | GV.SC-07 | SA-9, SR-6 | APO10 |
| Security terms in vendor contracts | CC9.2 | A.5.20, A.5.23 | GV.SC-05 | SA-4, SA-9, SR-8 | APO09, APO10 |
| Data classification | C1.1 | A.5.12, A.5.13 | ID.AM-05, ID.AM-07 | RA-2 | APO14 |
| Retention and disposal | C1.2, CC6.5 | A.5.33, A.7.14, A.8.10 | ID.AM-08 | SI-12, MP-6 | APO14, DSS05 |
| Preserving evidence and records | C1.1 | A.5.28, A.5.33 | ID.AM-08 | AU-11, SI-12 | APO14, MEA03 |
| Awareness and training | CC1.4, CC2.2 | Clause 7.3, A.6.3 | PR.AT-01, PR.AT-02 | AT-2, AT-3, AT-4 | APO07 |
| Asset inventory | CC6.1 | A.5.9, A.5.11 | ID.AM-01, ID.AM-02, ID.AM-08 | CM-8, PM-5 | BAI09, BAI10 |
| Encryption at rest and in transit | CC6.1, CC6.7 | A.8.24 | PR.DS-01, PR.DS-02 | SC-8, SC-13, SC-28 | DSS05 |
| Key and certificate management | CC6.1 | A.8.24 | PR.DS-01, PR.DS-02 | SC-12, SC-17 | DSS05 |
| Physical access | CC6.4 | A.7.1, A.7.2, A.7.4 | PR.AA-06, DE.CM-02 | PE-2, PE-3, PE-6, PE-8 | DSS05 |
| Power, fire, heat, and water protection | A1.2 | A.7.5, A.7.11 | PR.IR-02 | PE-9, PE-11, PE-13, PE-14, PE-15 | DSS01 |
| Secure software development | CC8.1 | A.8.25, A.8.28, A.8.29 | PR.PS-06 | SA-3, SA-11, SA-15 | BAI03 |
| Open source and build integrity | CC6.8, CC8.1 | A.5.21, A.8.4 | ID.RA-09 | SR-3, SR-4, SI-7, CM-14 | BAI03, APO10 |
| Cloud services and settings | CC6.1, CC6.6 | A.5.23, A.8.9 | PR.PS-01, PR.IR-01, GV.SC-02 | CM-6, SC-7, SA-9 | BAI10, DSS05 |
| Protecting and keeping logs | CC7.2 | A.8.15, A.8.17 | PR.PS-04 | AU-8, AU-9, AU-11 | DSS05 |
| Fraud risk | CC3.3 | A.5.3, A.5.28 | ID.RA-03, ID.RA-05 | AC-5, PM-12, RA-3 | APO12, DSS06 |
| Insider risk | CC1.4, CC6.2, CC7.2 | A.6.1, A.6.5, A.8.12, A.8.16 | GV.RR-04, DE.CM-03, PR.AA-05 | PM-12, PS-3, PS-4, PS-5, IR-4(6) | APO07, DSS05 |
| Board oversight and reporting | CC1.2, CC2.2 | Clauses 5.1, 9.3 | GV.OV-01, GV.RM-05, GV.RR-01 | PM-6, PM-9 | EDM03, EDM05 |
| Privacy impact assessment | Privacy criteria (P series) | A.5.34 | GV.OC-03 | RA-8 | APO12, MEA03 |
| Legal and regulatory requirements | CC3.4 | A.5.31 | GV.OC-03 | "-1" control in each family | MEA03 |
| Control monitoring and evaluation | CC4.1 | Clause 9.2, A.5.35, A.5.36 | ID.IM-01 | CA-2, CA-7 | MEA01, MEA02 |
| Reporting and fixing deficiencies | CC4.2 | Clause 10.2 | ID.IM-01, ID.RA-06 | CA-5 | MEA02 |

The NIST SP 800-53 numbers were checked against NIST's published Release 5.2.0 catalog. The CSF 2.0 numbers were checked against NIST's published catalog too. The SOC 2, ISO, and COBIT numbers were not checked against the licensed texts. The grouping by theme is this library's own judgment.

A1 criteria apply only when Availability is in the SOC 2 scope. C1 criteria apply only when Confidentiality is.

## Old to New References

### ISO 27001:2013 to 2022

| 2013 | 2022 |
|---|---|
| A.6.1.2 | A.5.3 |
| A.9.1.1 | A.5.15 |
| A.9.2.1 | A.5.16 |
| A.9.2.2, A.9.2.5, A.9.2.6 | A.5.18 |
| A.9.2.3 | A.8.2 |
| A.9.2.4 | A.5.17 |
| A.12.1.2, A.14.2.2, A.14.2.3, A.14.2.4 | A.8.32 |
| A.12.1.4, A.14.2.6 | A.8.31 |
| A.12.3.1 | A.8.13 |
| A.12.4.1 | A.8.15 |
| A.12.6.1 | A.8.8 |
| A.15.2.1, A.15.2.2 | A.5.22 |
| A.16.1.6 | A.5.27 |

The 2022 edition reuses some short numbers for different topics. For example, `A.6.1` is now screening, not access control. Check the title as well as the number.

### NIST CSF 1.1 to 2.0

| 1.1 | 2.0 |
|---|---|
| ID.GV-1 | GV.PO-01, GV.PO-02 |
| ID.SC-4 | GV.SC-07, ID.RA-10 |
| PR.AC-1 | PR.AA-01, PR.AA-05 |
| PR.AC-4 | PR.AA-05 |
| PR.AC-7 | PR.AA-03 |
| PR.IP-1 | PR.PS-01 |
| PR.IP-3 | PR.PS-01, ID.RA-07 |
| PR.IP-4 | PR.DS-11 |
| PR.PT-1 | PR.PS-04 |
| DE.CM-7 | DE.CM-01, DE.CM-03, DE.CM-06, DE.CM-09 |
| DE.CM-8 | ID.RA-01 |

CSF 2.0 uses two digits after the hyphen (`PR.AA-05`). CSF 1.1 uses one or two without a leading zero (`PR.AC-4`).
