# Policy Structure and Wording

## Section Order

| Section | Content |
|---|---|
| Header | Title, ID, owner, approver, version, effective date, next review date |
| Purpose | One or two sentences on the risk or obligation |
| Scope | People, systems, data, and locations. State what is excluded. |
| Requirements | Numbered statements, grouped by topic |
| Roles | Only duties that the requirements do not already assign |
| Exceptions | How to ask, who approves, the longest duration |
| Compliance | How it is checked, and what happens when it is not followed |
| Definitions | Only terms that a reader could misunderstand |
| Related documents | Standards, procedures, and policies |
| Version history | Version, date, author, approver, and change |

## Requirement Pattern

`[Role] must [action] [object] [within time or at frequency], and record it in [place].`

| Weak | Testable |
|---|---|
| Access should be reviewed regularly. | System owners must review all user access every quarter and record the result in the access review ticket. |
| Terminated users will be removed promptly. | IT must disable all accounts within [number] hours of the last working time that HR provides. |
| All changes must be appropriately approved. | The change manager must approve each production change before deployment. The person who developed the change must not approve it. |
| Data must be kept only as long as necessary. | Data owners must delete records at the end of the period set in the Retention Schedule, unless a legal hold applies. |

## Words to Replace

| Word | Ask |
|---|---|
| Regularly, periodically | How often? |
| Promptly, timely, immediately | Within what time, counted from what event? |
| Appropriate, adequate, sufficient | Judged by whom, against what? |
| Ensure | Who does what? |
| Where possible, as needed | Who decides, and is it recorded? |
| All | Is it really all, including vendors and service accounts? |

## Places Where Conflicts Often Appear

- Access removal time for leavers compared with role changes
- Review frequency for standard compared with privileged access
- Password rules in the policy compared with system settings
- Incident reporting time in the policy compared with customer contracts
- Retention periods in the policy compared with backup settings
- Exception approver in one policy compared with another

## Time Limits

State the starting event and the unit. "Within 24 hours" and "within one business day" differ over a weekend. For a leaver, say whether time starts at the notice, the last working time, or the official end date.
