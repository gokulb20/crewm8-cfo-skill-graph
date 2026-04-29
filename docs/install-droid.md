# Install for Factory Droid

```bash
# Clone the repository
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills

# Project-level skills (recommended)
cp -r ~/.cfo-skills/skills/* .factory/skills/

# Personal-level skills (available to all projects)
mkdir -p ~/.factory/skills
cp -r ~/.cfo-skills/skills/* ~/.factory/skills/
```

Droid loads SKILL.md files from `.factory/skills/` directories (project or personal level). The YAML frontmatter `name` and `description` fields are used for skill discovery. No special configuration file changes needed.
