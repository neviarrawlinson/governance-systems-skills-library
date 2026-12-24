# Business Continuity and Disaster Recovery Review Checklist

## Targets

- [ ] The business owner of the service is named.
- [ ] MTD, RTO, and RPO come from a BIA, or are listed as missing.
- [ ] The BIA and the plan were compared, with their dates.
- [ ] Any conflict between them is reported, not settled silently.

## Data

- [ ] Worst-case data loss is calculated, and includes the copy time.
- [ ] Backups are separate from production accounts, administrators, and location.
- [ ] The effect of corruption or an attack on replicated data is considered.

## Dependencies

- [ ] Identity, network, keys, applications, and vendors are listed.
- [ ] Each dependency is available before the service needs it.
- [ ] Uptime percentages are not accepted as recovery commitments.

## Test

- [ ] The type and scope of the test are stated.
- [ ] The start and stop of the clock are stated.
- [ ] Measured results are compared with the targets, not with a pass mark.
- [ ] Changes since the test were checked.

## People and Plan

- [ ] Each role has a different person as the alternate.
- [ ] The plan is reachable during an outage.
- [ ] The business owner approved the targets.

## Conclusion

- [ ] The rating separates what is planned from what is proven.
- [ ] No target was relaxed without the business owner.
- [ ] The statement for today claims no more than the evidence shows.
