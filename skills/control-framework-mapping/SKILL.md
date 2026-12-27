---
name: control-framework-mapping
description: Maps internal controls to SOC 2 Trust Services Criteria, ISO 27001:2022 Annex A, NIST CSF 2.0, NIST SP 800-53, and COBIT 2019, rates how fully each control meets each requirement, and lists coverage gaps. Use when building or reviewing a control matrix, crosswalk, or common control set, checking what a new framework adds, or updating outdated framework references.
---

# Control and Framework Mapping

## Purpose

Use this skill to show which framework requirements each internal control supports, how strongly, and what is left uncovered.

A mapping describes what a control is designed to address. It does not show that the control works. Use `control-testing-workpaper` to test a control, and `control-evidence-quality-check` to review evidence before submission. Use `regulatory-change-assessment` to find out whether a new rule applies, and when. Use `certification-readiness-assessment` to decide whether you are ready for an outside audit.

## Review Criteria

### Control Statement
- Does the control say who does what, how often, to which systems, and what record it leaves?
- Is it one control, or several joined together? Split joined controls before mapping them, and label the parts, such as CTL-010a and CTL-010b.
- Is it a control, or only a policy statement or a goal?

### Framework Version
- Which framework, edition, and scope apply? Do the reference numbers exist in that edition?
- Are old references present, such as ISO 27001:2013 (`A.9.2.3`) or NIST CSF 1.1 (`PR.AC-4`)?
- If the user supplies the framework text or their own control set, does the mapping use it in preference to the reference file?

### Mapping Strength
- Does the mapping rest on what the requirement asks for, not on a similar title?
- Does the control's scope match the requirement's scope? A control over one system does not cover a requirement over all systems.
- Does the control's frequency and timing match? A yearly review does not cover continuous monitoring.
- Which part of the requirement does the control leave unaddressed?

### Coverage
- Which in-scope requirements have no control, or only partial ones?
- Does one control carry many requirements, so that a single failure would affect all of them?
- Do several partial controls together cover the requirement? State what each contributes.

## Mapping Ratings

- **Full:** The control, as written, addresses the whole requirement for the whole scope.
- **Partial:** The control addresses part of the requirement or part of the scope. State the missing part.
- **Supporting:** The control relates to the requirement, but no part of the requirement could be called met because of it. A yearly review mapped to continuous monitoring is one example.
- **Gap:** No control provided addresses the requirement. A planned control is a Gap until it operates.

When unsure between two ratings, use the lower one and say what would raise it. Never rate a mapping Full when the control's scope, owner, or frequency is missing.

## Mapping Status

- **Ready to Use:** References are current, every rating has a reason, and all in-scope requirements are mapped or listed as gaps. Gaps may remain, as long as they are visible.
- **Usable with Corrections:** Only reference numbers or minor wording need to change, and no rating changes as a result.
- **Not Ready:** A rating is overstated, a control cannot be mapped as written, or the scope is missing or not covered. The mapping must not be shared or relied on until this is fixed.

If both of the last two apply, use Not Ready.

## Required Output Format

### Mapping Summary

Frameworks and Editions:  
Scope:  
Mapping Status: Ready to Use / Usable with Corrections / Not Ready  
Primary Reason:

### Control Mapping

| Control | Requirement | Rating | Why | What Is Not Covered |
|---|---|---|---|---|
|  |  |  |  |  |

### Coverage Gaps

| Requirement | Gap | Recommended Control or Change | Suggested Owner |
|---|---|---|---|
|  |  |  |  |

### Reference Corrections

List outdated, incorrect, or unverified references and their replacements. Write "None" if there are none.

### Control Wording Fixes

Rewrite only the controls that cannot be mapped or tested as written. Put a bracketed placeholder where a fact is missing.

### Items to Confirm

List the assumptions and requirement texts that a person must check before relying on the mapping.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- When a reference number and its title disagree, map the control to the requirement it actually addresses, and record the correction.
- When several controls share a requirement, state their combined coverage below the mapping table.
- Map to the fewest requirements that truly fit. Long lists of weak mappings hide gaps.
- Do not invent controls, owners, frequencies, requirement numbers, or requirement text.
- Paraphrase requirements. ISO, AICPA, and COBIT texts are copyrighted, so ask the user to check wording against their licensed copy.
- Mark any reference that is not in the reference file and that the user did not supply as "Unverified".
- Do not state that the organization is compliant, certified, or audit-ready because of a mapping.
- For ISO 27001, remind the user that the Statement of Applicability decides which Annex A controls apply. For SOC 2, the criteria are not controls, and the organization chooses its own controls to meet them.
- Label recommended owners as recommendations, not facts.

## Reference Files

- Before choosing references, read `references/framework-reference.md` for current numbering, common control themes, and old-to-new conversions.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
