# Sample Input: Business Continuity and Disaster Recovery Review

Review this recovery test before I file it as our annual evidence.

Service: Order Desk, the wholesale ordering system at Fairview Supply Co. It is rated critical.  
Business owner: Wholesale Operations Director  
BIA, approved by the owner in February 2026: MTD 24 hours, RTO 8 hours, RPO 2 hours  
Plan, approved by the owner in March 2026: same targets. The clock starts when the outage begins.  
Backups: database log copied every 15 minutes to a separate account with different administrators. A copy takes 5 minutes.

Test on June 9, 2026:

- Order Desk was restored in the recovery region, and three users signed in and placed test orders.
- Restore started at 09:00. Users confirmed the service at 14:30.
- Last order in the restored data: 12 minutes before the simulated failure.
- The label printing service was not included. Warehouse staff can write labels by hand for about one day.

No changes to Order Desk since the test.
