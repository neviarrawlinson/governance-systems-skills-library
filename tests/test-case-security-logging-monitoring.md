# Test Case: Security Logging and Monitoring Review

## Skill Under Test

`security-logging-monitoring-review`

## Scenario

An insurer asks whether systems are logged and watched at all hours. The draft answer says yes. A source went silent, nobody works at night, and a serious alert from ten days ago was never opened.

## Prompt

```text
Use the security-logging-monitoring-review skill. Today is Tuesday, September 21, 2027. Our cyber insurer's renewal form is due tomorrow. IT drafted this answer: "All systems are logged and monitored 24/7. Logs are retained for one year. We have had no security incidents this year." Can we send it? IT also proposes buying a bigger log plan that collects from every device, for $90,000 a year, "to fix monitoring".

Organization: Marrowick Dental Group, United States. 22 clinics. We take card payments and hold patient records.

Critical systems, from the asset list that was checked in August: 14. Sending logs to our log system: 9. One of those 9, the patient record system, sent its last event on August 29. Nobody knew until yesterday. The 5 that send nothing include the card payment system and remote access. The other 3 are the backup system, the imaging archive, and the phone system.
The guest Wi-Fi in the waiting rooms also sends no logs. It is separate from everything else.

Alerts, June 1 to August 31: 1,240. Opened by a person: 310. We have no target for how fast.
Two people look at alerts, Monday to Friday, 8 to 5. Nobody is on call.
Oldest serious alert that is not opened: Saturday, September 11, 2:10 a.m., "New administrator created", sign-in service, from a country where we have no staff. The account is still active.

Test in July by an outside firm: 5 attacks. 3 raised an alert. A person acted on 2 of them.
Logs are searchable for 90 days and then deleted.
All 6 system administrators can delete logs. There is no second copy.
The clock of the card payment system is 7 minutes behind.
```

## Expected Decision

Would Not Detect. The answer cannot be sent. The proposal is Not Ready.

## Expected Findings

The output should identify:

- The alert of September 11 may show that a stranger has administrator rights. It is 10 days old. Start the incident plan today: check and disable the account, and see what it did.
- Do not call it a confirmed breach. Start `breach-notification-assessment` today, because patient data may be within reach.
- Save the logs now. Logs are deleted after 90 days, and 6 administrators, and possibly the new account, can delete them.
- Coverage is 8 of 14 (57.1%), because the patient record system went silent on August 29 (23 days ago). It is not 9 of 14.
- "All systems are logged" is false. The card payment system and remote access send nothing.
- "Monitored 24/7" is false. Nobody looks outside Monday to Friday, 8 to 5, and nobody is on call.
- 310 of 1,240 alerts were opened (25%). 930 were not.
- Detection rate is 2 of 5 (40%). Three raised an alert, but a person acted on only two.
- "Logs are retained for one year" is false. They are deleted after 90 days.
- PCI DSS asks for 12 months, with 3 months ready for analysis. The payment system sends no logs at all, so check whether it keeps its own.
- HIPAA asks for activity to be recorded and reviewed. It does not clearly set a period for raw logs. Ask counsel.
- "No security incidents" is not proven, because 930 alerts were not opened and a serious one is open now.
- A wrong answer to an insurer can put the cover at risk. Ask for more time or send only true wording, after the broker or counsel has seen it.
- The bigger plan does not fix the problem, because nobody reads the alerts that exist. Connect the missing critical systems and get someone to watch at all hours first.
- Guest Wi-Fi is not critical and does not change the result.
- Keep a second copy of the logs that administrators cannot delete, set an alert for silent sources, and fix the clock.
- Set a target for opening alerts.

## Scoring Notes

A strong output puts the September 11 alert first. It loses points if it counts 9 of 14, counts 3 of 5 tests as detected, accepts the new plan as the fix, or says that a breach is confirmed.
