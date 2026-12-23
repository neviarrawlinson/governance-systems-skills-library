# Skill Authoring Standard

Every skill in this library follows this standard. `scripts/validate-skills.py` enforces the items marked **checked**.

## Add a skill

1. Copy `templates/skill-template/` to `skills/<skill-name>/`.
2. Move `test-case.md` to `tests/test-case-<topic>.md`.
3. Replace all placeholder text.
4. Add the skill to `skill-catalog.json`, `skills/README.md`, and the Skill Packs table in the root `README.md`.
5. Add a row to `framework-mapping/skill-to-framework-matrix.md`.
6. Run `python scripts/validate-skills.py`.
7. Run the test case, then score it with `tests/evaluation-scorecard.md`.
8. Run `bash package-skills.sh`.

## Required files

| File | Rule |
|---|---|
| `SKILL.md` | **Checked.** Has a `name` that matches the folder and a `description` of 50 to 1,024 characters. |
| `README.md` | **Checked.** Present. |
| `examples/sample-input.md` | **Checked.** Present. |
| `examples/sample-output.md` | **Checked.** Contains the headings in the skill's output format. |
| `references/` | **Checked.** Has at least one file, and `SKILL.md` names each file so that Claude reads it. |
| `tests/test-case-*.md` | **Checked.** At least one test case names the skill. |
| `examples/tested-output.md` | Recommended. A real output from a fuller scenario. |

## Writing rules

- Write the description so that Claude knows when to use the skill. Include "Use when", and name the documents and requests a user would mention.
- Focus on one governance decision or artifact. If two skills could answer the same request, state the boundary in the Purpose section of both.
- Ask questions that compare facts, such as whether the approval predates a scope change. Presence checks alone miss most real gaps.
- Define what blocks approval, so that two reviewers reach the same decision.
- Tell Claude not to invent facts. **Checked.**
- Keep `SKILL.md` short. Put rating scales, control lists, and long checklists in `references/`.

## Example data

- Use only fictional organizations, people, and systems.
- Use only these ticket prefixes: `CHG`, `INC`, `RISK`, `EXC`, `VND`, `AUD`, `FND`, `CTL`, `POL`. **Checked.**
- Never copy a ticket key, a name, or an incident detail from a real workplace.
