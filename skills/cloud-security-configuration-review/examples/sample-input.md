# Sample Input: Cloud Security Configuration Review

Can our new booking site go live on Monday? Today is October 7, 2027.

Organization: Thistledown Ferries, a small ferry company  
Environment: one new cloud account for the booking site. It is on our bill, and we have no other account.  
Data: passenger names, emails, and trips. Payments are handled on the payment provider's own page.  
Posture report, October 6, using the current benchmark: 118 of 120 checks passed. Nothing is suppressed.  
Failed checks: a cost alert is not set, and one storage area is public. The public area holds only timetables and photos for the website. The web manager approved it on September 20.  
Administrators: 3 people, all through single sign-on with a security key. Root account: security key, not used since setup.  
Database: not reachable from the internet, encrypted. Reads are logged.  
Logs go to a separate account at our IT provider. The posture tool sends alerts to the IT lead.  
A rule blocks new public storage unless it is approved.  
Restore test: October 1, worked.  
Responsibility list: written and signed by the IT lead.
