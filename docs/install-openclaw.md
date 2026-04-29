# Install for OpenClaw

```bash
# Clone the repository
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills

# OpenClaw loads skills from ~/.openclaw/skills/
mkdir -p ~/.openclaw/skills
cp -r ~/.cfo-skills/skills/* ~/.openclaw/skills/

# Verify
claw skills list | grep -E "cfo|transaction|cash|fundraising|budget|board"
```

OpenClaw loads SKILL.md files from `~/.openclaw/skills/` at startup. Skills are filtered by environment variables if configured. All CFO skills use flat universal frontmature with no OpenClaw-specific configuration needed.
