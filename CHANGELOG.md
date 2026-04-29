# Changelog

## 2.0.0 (2026-04-29)

Major refactor — agent-agnostic, universal format.

**Format changes:**
- Removed `metadata.hermes:` namespace from all 36 skills
- Flattened YAML frontmatter to universal fields: `name`, `description`, `version`, `author`, `maintainer`, `license`, `homepage`, `tags`, `related_skills`, `inputs_required`, `deliverables`, `compatible_agents`
- Added `author: Crewm8` and `maintainer: Gokul (github.com/gokulb20)` to every skill
- Added `homepage: https://crewm8.ai` to every skill
- Added `inputs_required`, `deliverables`, `compatible_agents` to every skill
- Bumped `version` from `1.0.0` / `1.1.0` to `2.0.0`

**New sections added to every skill:**
- `Purpose` — one-paragraph why-this-matters
- `Quick Reference` — key concepts/ratios/formulas at a glance
- `Done Criteria` — verifiable completion conditions
- `Verification` — how to confirm quality

**Renamed sections across all skills:**
- `Anti-Patterns` → `Pitfalls`
- `Example Invocations` → `Example`

**New documents:**
- `GLOSSARY.md` — centralized CFO term definitions
- `CHANGELOG.md` — this file
- `CONTRIBUTING.md` — how to add/improve skills
- `SKILL_GRAPH.md` — skill dependency diagram + walkthrough
- `docs/install-*.md` — per-agent install guides

**README overhaul:**
- Renamed to "CFO Skills by Crewm8"
- Added multi-agent install instructions
- Added skill graph Mermaid diagram
- Rebranded completely as Crewm8 offering

## 1.0.0 (2026-04-28)

Initial release.
- 35 skills across 6 tiers
- Hermes Agent-compatible format
- Initial SKILL.md files with CFO-grade heuristics and workflows
