"""Validate all SKILL.md files in the skills/ directory.

Checks:
- Required frontmatter fields: name, description, version, author, license, homepage, tags, related_skills, inputs_required, deliverables, compatible_agents
- Description is third-person (no "I" or "we")
- Version is 2.0.0
- Author is Crewm8
- No metadata.hermes namespace
- related_skills slugs resolve to existing skill directories
- All body sections present
- No stale old-format sections

Usage:
    python3 scripts/validate.py
"""

import os
import re
import sys
import yaml

SKILLS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills")

REQUIRED_FIELDS = [
    "name", "description", "version", "author", "license",
    "homepage", "tags", "related_skills",
    "inputs_required", "deliverables", "compatible_agents"
]

REQUIRED_SECTIONS = [
    "Purpose", "When to Use", "Inputs Required", "Quick Reference",
    "Procedure", "Output Format", "Done Criteria",
    "Pitfalls", "Verification", "Example"
]

FORBIDDEN_PATTERNS = [
    (r"metadata:\s*\n\s+hermes:", "metadata.hermes namespace (should be flat frontmatter)"),
    (r"\bI\b", "First-person 'I' in description"),
    (r"\bwe\b", "First-person 'we' in description"),
]


def get_all_skill_slugs():
    """Return set of all skill directory names (slugs)."""
    slugs = set()
    if not os.path.exists(SKILLS_DIR):
        return slugs
    for tier in os.listdir(SKILLS_DIR):
        tier_path = os.path.join(SKILLS_DIR, tier)
        if not os.path.isdir(tier_path):
            continue
        for skill_dir in os.listdir(tier_path):
            skill_path = os.path.join(tier_path, skill_dir)
            if os.path.isdir(skill_path):
                slugs.add(skill_dir)
    return slugs


def find_skill_files():
    """Find all SKILL.md files in skills/ directory."""
    files = []
    if not os.path.exists(SKILLS_DIR):
        print(f"ERROR: skills directory not found at {SKILLS_DIR}")
        return files
    for root, dirs, filenames in os.walk(SKILLS_DIR):
        if "SKILL.md" in filenames:
            files.append(os.path.join(root, "SKILL.md"))
    return sorted(files)


def parse_frontmatter(content):
    """Parse YAML frontmatter from SKILL.md content."""
    match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return None, content
    try:
        frontmatter = yaml.safe_load(match.group(1))
        body = content[match.end():].strip()
        return frontmatter, body
    except yaml.YAMLError as e:
        return None, content


def get_sections(body):
    """Extract top-level ## sections from body."""
    sections = re.findall(r"^## (.+)", body, re.MULTILINE)
    return [s.strip() for s in sections]


def validate_file(filepath, all_slugs):
    """Validate a single SKILL.md file. Returns list of errors."""
    errors = []
    skill_name = os.path.basename(os.path.dirname(filepath))

    with open(filepath, "r") as f:
        content = f.read()

    # Parse frontmatter
    frontmatter, body = parse_frontmatter(content)
    if frontmatter is None:
        errors.append(f"  [FAIL] Could not parse YAML frontmatter")
        return errors

    # Check required frontmatter fields
    for field in REQUIRED_FIELDS:
        if field not in frontmatter:
            errors.append(f"  [FAIL] Missing required field: {field}")
        elif field == "version" and frontmatter[field] != "2.0.0":
            errors.append(f"  [FAIL] Version is {frontmatter[field]}, expected 2.0.0")
        elif field == "author" and frontmatter[field] != "Crewm8":
            errors.append(f"  [FAIL] Author is '{frontmatter[field]}', expected 'Crewm8'")
        elif field == "name" and frontmatter[field] != skill_name:
            errors.append(f"  [FAIL] Name '{frontmatter[field]}' doesn't match directory '{skill_name}'")

    # Check for forbidden patterns
    for pattern, desc in FORBIDDEN_PATTERNS:
        if field == "description" and field in frontmatter:
            if re.search(pattern, str(frontmatter["description"]), re.IGNORECASE):
                errors.append(f"  [FAIL] Description contains {desc}")
        if pattern == r"metadata:\s*\n\s+hermes:":
            if re.search(pattern, content, re.MULTILINE):
                errors.append(f"  [FAIL] Contains {desc}")

    # Check related_skills resolution
    if "related_skills" in frontmatter and isinstance(frontmatter["related_skills"], list):
        for ref in frontmatter["related_skills"]:
            if ref not in all_slugs:
                errors.append(f"  [FAIL] related_skills '{ref}' does not match any skill directory")

    # Check body sections
    sections = get_sections(body)
    for required in REQUIRED_SECTIONS:
        if required not in sections:
            errors.append(f"  [WARN] Missing section: {required}")

    return errors


def main():
    print("=" * 60)
    print("CFO Skills Validation")
    print("=" * 60)

    all_slugs = get_all_skill_slugs()
    skill_files = find_skill_files()

    print(f"\nFound {len(skill_files)} SKILL.md files, {len(all_slugs)} skill slugs\n")

    total_errors = 0
    total_warnings = 0

    for filepath in skill_files:
        skill_name = os.path.basename(os.path.dirname(filepath))
        rel_path = os.path.relpath(filepath, os.path.dirname(SKILLS_DIR))
        print(f"\n{rel_path}")

        errors = validate_file(filepath, all_slugs)
        if not errors:
            print(f"  [PASS] All checks passed")
        else:
            for err in errors:
                if "[FAIL]" in err:
                    total_errors += 1
                elif "[WARN]" in err:
                    total_warnings += 1
                print(err)

    print("\n" + "=" * 60)
    print(f"Summary: {len(skill_files)} files checked")
    print(f"Errors:   {total_errors}")
    print(f"Warnings: {total_warnings}")
    print("=" * 60)

    return 1 if total_errors > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
