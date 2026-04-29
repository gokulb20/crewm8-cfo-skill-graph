# Install for Any Markdown-Skill-Aware Agent

```bash
# Clone the repository
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills
```

Point your agent at the `skills/` directory. The canonical format is:

```yaml
---
name: skill-name
description: Third-person description used for skill matching (the agent reads this to decide when to load the skill)
---
```

All CFO skills follow this universal format with flat YAML frontmatter. No agent-specific metadata, no proprietary namespaces. Works with any agent that can read SKILL.md files.

## If your agent loads skills from a specific directory

```bash
cp -r ~/.cfo-skills/skills/* /path/to/your/agent/skills/
```

## If your agent accepts markdown context files

Copy individual SKILL.md files as knowledge base documents or reference files. No special configuration needed.
