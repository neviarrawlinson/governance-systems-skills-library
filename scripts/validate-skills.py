#!/usr/bin/env python3
"""Validate skill folders against docs/skill-authoring-standard.md."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
TEMPLATE_DIR = ROOT / "templates" / "skill-template"
NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)")
TICKET_RE = re.compile(r"\b([A-Z]{2,8})-\d{3,}\b")
FICTIONAL_PREFIXES = {"CHG", "INC", "RISK", "EXC", "VND", "AUD", "FND", "CTL", "POL"}
STANDARD_PREFIXES = {"ISO", "NIST", "SP", "SOC", "SSAE", "ISAE", "AES", "SHA", "RSA", "FIPS"}
REQUIRED_FILES = ["README.md", "examples/sample-input.md", "examples/sample-output.md"]


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    data = {}
    for line in text[4:end].strip().splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def output_headings(text):
    """Return the level 3 headings of the first section titled '... Format'."""
    match = re.search(r"^## [^\n]*Format\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return re.findall(r"^### (.+?)\s*$", match.group(1), re.M) if match else []


def check_skill(skill_dir, tested_skills):
    name = skill_dir.name
    errors = []
    if not NAME_RE.match(name):
        errors.append("folder name must use lowercase letters, numbers, and hyphens (64 characters at most)")
    for relative in REQUIRED_FILES:
        if not (skill_dir / relative).exists():
            errors.append(f"missing {relative}")

    skill_file = skill_dir / "SKILL.md"
    if not skill_file.exists():
        return errors + ["missing SKILL.md"]
    text = skill_file.read_text(encoding="utf-8")

    frontmatter = parse_frontmatter(text)
    if not frontmatter:
        errors.append("missing YAML frontmatter")
    else:
        description = frontmatter.get("description", "")
        if frontmatter.get("name") != name:
            errors.append("frontmatter name must match folder name")
        if not 50 <= len(description) <= 1024:
            errors.append("description must be 50 to 1,024 characters")
        if "use when" not in description.lower():
            errors.append("description must say when to use the skill ('Use when ...')")

    if not re.search(r"do not (invent|fill in)", text, re.I):
        errors.append("SKILL.md must tell Claude not to invent facts")

    references = [p for p in (skill_dir / "references").glob("**/*") if p.is_file()]
    if not references:
        errors.append("references/ needs at least one file")
    for path in references:
        relative = path.relative_to(skill_dir).as_posix()
        if relative not in text:
            errors.append(f"SKILL.md does not mention {relative}, so Claude will not read it")

    headings = output_headings(text)
    if not headings:
        errors.append("SKILL.md needs a '## ... Format' section with '###' headings")
    sample = skill_dir / "examples" / "sample-output.md"
    if sample.exists():
        found = set(re.findall(r"^#+ (.+?)\s*$", sample.read_text(encoding="utf-8"), re.M))
        for heading in headings:
            if heading not in found:
                errors.append(f"sample-output.md is missing the heading '{heading}'")

    if name not in tested_skills:
        errors.append("no test case in tests/ names this skill")
    return errors


def check_indexes(skill_names):
    errors = []
    catalog = json.loads((ROOT / "skill-catalog.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    listed = [skill["name"] for skill in catalog["skills"]]
    if sorted(listed) != sorted(skill_names):
        difference = sorted(set(listed) ^ set(skill_names)) or "duplicate entries"
        errors.append(f"skill-catalog.json does not match skills/: {difference}")
    if catalog["version"] != manifest["version"]:
        errors.append("skill-catalog.json and plugin.json versions differ")
    for relative in ["README.md", "skills/README.md", "framework-mapping/skill-to-framework-matrix.md"]:
        text = (ROOT / relative).read_text(encoding="utf-8")
        for name in skill_names:
            if f"`{name}`" not in text:
                errors.append(f"{relative} does not list {name}")
    return errors


def check_markdown():
    errors = []
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT).as_posix()
        if relative.startswith((".git/", "node_modules/")):
            continue
        text = path.read_text(encoding="utf-8")
        # Snippet files hold README fragments whose links are relative to the root.
        base = ROOT if relative.endswith("-snippet.md") else path.parent
        for link in LINK_RE.findall(text):
            if not re.match(r"[a-z]+:", link) and not (base / link).exists():
                errors.append(f"{relative}: broken link {link}")
        for prefix in sorted(set(TICKET_RE.findall(text)) - FICTIONAL_PREFIXES - STANDARD_PREFIXES):
            errors.append(f"{relative}: ticket prefix {prefix} is not an approved fictional prefix")
    return errors


def main():
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()) if SKILLS_DIR.exists() else []
    if not skill_dirs:
        print("Skill validation failed:\n- no skill folders found in skills/")
        return 1

    tested_skills = set()
    for path in (ROOT / "tests").glob("test-case-*.md"):
        match = re.search(r"^## Skill Under Test\s+`([^`]+)`", path.read_text(encoding="utf-8"), re.M)
        if match:
            tested_skills.add(match.group(1))

    errors = []
    for skill_dir in skill_dirs:
        errors += [f"{skill_dir.name}: {error}" for error in check_skill(skill_dir, tested_skills)]
    errors += check_indexes([p.name for p in skill_dirs])
    errors += check_markdown()
    if not (TEMPLATE_DIR / "SKILL.md").exists():
        errors.append("templates/skill-template/SKILL.md is missing")

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"All {len(skill_dirs)} skills passed validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
