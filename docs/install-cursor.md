# Install for Cursor

```bash
# Clone the repository
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills

# Cursor looks for skills in .cursor/skills/ within the project
ln -s ~/.cfo-skills/skills /path/to/your/project/.cursor/skills/

# Or copy directly
cp -r ~/.cfo-skills/skills/* /path/to/your/project/.cursor/skills/
```

Optionally reference the skills in your `.cursorrules` file:

```
You have CFO skills available at ~/.cfo-skills/skills/. These cover financial operations, cash & treasury, fundraising, FP&A, reporting & compliance, and strategic advisory.
```
