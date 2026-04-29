# Install for Hermes Agent

```bash
# Clone the repository
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills

# Hermes discovers skills from its skills directory
# Symlink the skills directory
ln -s ~/.cfo-skills/skills/* ~/.hermes/skills/

# Or copy directly
cp -r ~/.cfo-skills/skills/* ~/.hermes/skills/

# Verify
hermes skills list | grep -E "cfo|transaction|cash|fundraising|budget|board"
```

Hermes loads SKILL.md files with YAML frontmatter at startup. The `name` and `description` fields are used for skill discovery. The `metadata.hermes` namespace has been replaced with flat universal frontmatter — no backward-compatibility issues.
