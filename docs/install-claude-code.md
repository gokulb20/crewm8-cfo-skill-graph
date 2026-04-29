# Install for Claude Code

```bash
# Clone the repository
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills

# Claude Code looks for skills in .claude/skills/ within the project
# Symlink the skills directory into your project
ln -s ~/.cfo-skills/skills /path/to/your/project/.claude/skills/

# Or copy directly
cp -r ~/.cfo-skills/skills/* /path/to/your/project/.claude/skills/

# For global access (all projects), symlink to home directory
mkdir -p ~/.claude/skills
cp -r ~/.cfo-skills/skills/* ~/.claude/skills/
```

Claude Code reads SKILL.md files with YAML frontmatter (specifically `name` and `description` fields) to make skills discoverable. The `description` field is used by Claude to match skills to user requests. Descriptions are written in third person per Claude Code best practices.
