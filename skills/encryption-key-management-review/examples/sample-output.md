# Sample Output: Encryption and Key Management Review

Yes, the statement is true for the donor database, its backups, and the links that you listed.

### Encryption Review Summary

Scope: Donor database, its backups, and links to it  
Mode: Review  
Sensitive Data: Donor names, addresses, and gift history  
Recommended Decision: Adequate  
Can the Claim Be Made?: Yes  
Primary Reason: Data is encrypted in storage, in backups, and on the network, and the people who manage the key cannot read the data.

### Act Now

None.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
| Encrypted at rest | True | AES-256 on the database and its backups |
| Encrypted in transit | True | TLS 1.2 or 1.3 only, checked September 10, 2026 |

### Data and Encryption

| Data Store or Link | Encryption and Layer | Stops | Does Not Stop | Result |
|---|---|---|---|---|
| Donor database | AES-256, database storage | Stolen disks and copied files | The two database administrators, or a stolen staff account | Good |
| Backups | Same key | Copied backups | Someone with access to both the backup and the key | Good |
| Website and staff links | TLS 1.2 and 1.3 | Listening on the network | Theft at either end | Good |

### Keys and Access

| Key or Group | Who Can Use, Change, or Delete It | Rotation | Recovery | Issue |
|---|---|---|---|---|
| Donor database key | Used by the database service. Managed by 2 security staff who cannot read the data. | Yearly, last February 3, 2026. 1 / 1 = 100% on time. | 30-day wait with an alert | None |

### Algorithms, Modules, and Certificates

| Item | In Use | Status | Action |
|---|---|---|---|
| Encryption at rest | AES-256 | Approved | None |
| Links | TLS 1.2 and 1.3 | Current | None |
| Public certificates | 4, renewed by a tool | Ready for shorter lifetimes | None |

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| Database administrators can read donor data | Low | Encryption at this layer does not stop them. They need the access for their work. | Include them in the next access review | Recommended: IT manager | December 31, 2026 |

### Long-Term Secrecy

Donor records are kept 7 years, to 2033 for this year's records. No data was named that must stay secret past 2035. Ask vendors about post-quantum support at the next renewal.

### Statement That Can Be Made Today

"Donor data in our donor database and its backups is encrypted at rest with AES-256, and in transit with TLS 1.2 or later, as checked in September 2026."

### Missing Information

None that would change the decision.

### Encryption Record Note

Reviewed September 14, 2026. The donor database and its backups use AES-256 with a key that is managed by staff who cannot read the data. Links use TLS 1.2 or later. Key rotated February 3, 2026. Decision: Adequate.

### Recommended Next Action

The development director can send the statement to the sponsor.
