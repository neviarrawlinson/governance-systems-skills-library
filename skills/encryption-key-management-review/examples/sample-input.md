# Sample Input: Encryption and Key Management Review

A sponsor asks us to confirm: "Donor data is encrypted at rest and in transit." Is that true? Today is September 14, 2026.

Organization: Oxmere Theatre Company  
Donor database: names, addresses, gift history. Cloud database with AES-256 encryption at rest. The key is in the cloud key service.  
Key access: the database service uses it. Two security staff manage it. They cannot read the donor database. Two database administrators can read the data and cannot manage the key. Key logs go to a separate account.  
Rotation: yearly, last on February 3, 2026. Deletion wait: 30 days, with an alert.  
Backups: made by the cloud database, encrypted with the same key. Copy of the monthly export: none are kept.  
Links: website and staff access use TLS 1.2 or 1.3 only. Checked September 10.  
Certificates: 4 public certificates, renewed by a tool.  
Donor records are kept 7 years.
