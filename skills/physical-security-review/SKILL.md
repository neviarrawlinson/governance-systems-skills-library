---
name: physical-security-review
description: Reviews whether offices, server rooms, branches, and storage areas keep out people who should not be there, by comparing who can enter with who needs to, testing whether doors, cameras, alarms, visitor logs, and keys work, and checking power, fire, and water protection. Use when reviewing badge access, visitors, a data center or server room, a site visit or tailgating test, a lost key or badge, a new site, or a claim such as "access to our server room is restricted and logged".
---

# Physical Security Review

## Purpose

Use this skill to decide whether a place protects the people, equipment, and information inside it, and whether a claim about it is true.

A lock shows an intention. The question is who can get in, who did, and whether anyone would notice.

This skill reviews records and observations. It does not test locks or plan a break-in. It is not a fire, building, or workplace safety inspection. Use `breach-notification-assessment` at once if a device or papers with sensitive data may have been taken or seen. Use `user-access-review` for accounts in systems, `asset-inventory-review` for equipment that cannot be found, `business-continuity-review` for recovery after losing a site, `data-classification-retention-review` for destroying media, and `privacy-impact-assessment` before using fingerprints, faces, or new cameras.

## Modes

- **Site:** Check a place, or a claim about it.
- **Plan:** Check a design, a move, or a policy before it is used.

If the place belongs to a provider, such as a cloud or colocation company, check what the provider's report proves with `soc-report-review`, and review here only what you control, such as your list of people who may enter.

## Review Criteria

### What Is Worth Protecting
- What is in each area, and what would happen if a stranger spent ten minutes there?
- Do the zones match that: public, staff, restricted?

### Who Can Get In
- Who can open each restricted door by badge, key, PIN, or master key? Compare each name with who needs it today.
- Do leavers, contractors, and cleaners still have access? How fast is it removed?
- Is any PIN shared, or any key missing?

### Whether the Barriers Work
- Are doors propped open, or followed through by others? What did a test show, and how many tries were there?
- Is there another way in: a rear door, a ceiling, a loading bay, a window?

### Whether Anyone Would Notice
- Do cameras work and cover the door? Does someone respond to an alarm?
- Are entries logged, are the logs reviewed, and are they kept long enough to look into an event that is found late?
- Does the visitor log match who really came?

### Equipment, Media, and Papers
- Are screens, papers, printers, backup media, network ports, and payment terminals protected?
- How does equipment leave the site, and who approves it?

### Power, Fire, Heat, and Water
- When were the backup power, smoke detection, fire suppression, and temperature alarms last tested? Who receives the alarm at night?

### Safety
- Would any control stop people from getting out in an emergency?

## Decision Standards

- **Protected:** Only people with a current need can enter restricted areas, the barriers work, entries are recorded and would be noticed, and equipment protection was tested on time.
- **Protected with Actions:** The main barriers work. Only Medium and Low issues are open, or a High issue has a working control that covers it now. Each has an owner and a date.
- **Not Protected:** Any one of these is true for a restricted area: people without a need can enter and nobody would notice, a barrier does not work, a missing key or shared code opens it, or sensitive media or equipment sits where the public or any member of staff can take it.
- **Cannot Determine:** What is inside, who can enter, or whether the barriers work is unknown, and no fact shows Not Protected.

In Plan mode, use **Ready**, **Ready with Changes**, or **Not Ready**. Not Ready means that the place would be Not Protected if it were built that way, or that people could be trapped. A proposal that does not solve the problem, or that needs a legal check first, is also Not Ready. If a Site review includes proposals, give each one its decision under Proposals to Change or Refuse.

For a staff or public area, use Not Protected if sensitive things are kept there without a lock, or if strangers can reach a restricted area through it unnoticed. Otherwise its gaps are issues, and Protected with Actions is enough. Payment terminals count as equipment to protect, but do not make an area restricted. Use Cannot Determine only if you cannot tell whether anything sensitive is there.

If several places are reviewed, decide for each one, and use the worst result as the overall decision.

If the user has a claim to check, judge each part: **True**, **True in Part**, **False**, or **Not Proven**. A part that says "only", "all", or "every" and has a known exception cannot be sent.

Rate each issue Low, Medium, High, or Critical with the guide.

## Required Output Format

### Physical Security Summary

Places:  
Mode: Site / Plan  
What They Hold:  
Recommended Decision:  
Can the Claim Be Made?: Yes / No / Not Applicable  
Primary Reason:

### Act Now

List any danger to people, any open way in, and any device or paper that may be missing, with the first step. Write "None" if there are none.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
|  |  |  |

Write "Not applicable" if there is no claim.

### Decision by Place

| Place | What It Holds | Decision | Main Reason |
|---|---|---|---|
|  |  |  |  |

### Who Can Enter

| Place and Way In | Can Enter | Need It Today | No Current Need | Action |
|---|---|---|---|---|
|  |  |  |  |  |

Show the arithmetic. Count badges, keys, and codes separately.

### Barriers and Detection

| Control | What the Facts Show | Works? | Gap |
|---|---|---|---|
|  |  |  |  |

### Equipment, Media, and Environment

| Item | State | Last Test or Check | Gap |
|---|---|---|---|
|  |  |  |  |

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

### Proposals to Change or Refuse

List any proposed control that could trap people, break a law, or not solve the problem, with a better choice. Write "None" if there are none.

### Statement That Can Be Made Today

Write wording that the facts support. Write "Not applicable" if no one needs a statement.

### Missing Information

List only what could change a decision or a rating.

### Site Record Note

Write a concise note that can be pasted into the site or audit record. Do not include codes, key numbers, or a route in.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Do not invent counts, tests, dates, owners, or names.
- **People come first.** Never recommend a lock, chain, or barrier that stops people from leaving in an emergency. A door that is misused needs an alarm, a camera, or a fix for the reason it is propped open. Send fire and exit questions to the fire safety officer or the local fire authority.
- Never repeat a door code or an alarm code. If one appears in the input, say that it was shared and should be changed.
- Do not describe how to get past a lock, a camera, or a guard. Say what failed and how to fix it.
- A badge log shows that a badge was used. It does not show who followed the person in.
- A camera that nobody watches and that overwrites itself in days records an event. It does not stop one.
- Remove access first when a person has no need, and ask questions after. Check with the owner before removing the only person who can respond at night.
- A small test shows that a problem exists. Do not present it as an exact rate for the whole site.
- Do not blame a person who was fooled in a test. Fix the reason.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before judging access, barriers, or ratings, read `references/site-guide.md` for zones, defaults, ratings, and rules.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
