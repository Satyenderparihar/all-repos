# 🤖 How to Use Agency Agents in Claude Code

There are two primary ways to run any Agency Agent inside Claude Code:

### Method 1: Project System Prompt / AGENTS.md (Recommended)
Copy the agent's markdown content or append it to your project's `AGENTS.md` or `CLAUDE.md`:
```bash
# Example: Activate the Whimsy Injector for your frontend
cat design/design-whimsy-injector.md >> CLAUDE.md
```

### Method 2: Inline Prompt Activation
Simply reference the file directly in your Claude Code chat:
```
Hey Claude, read design/design-ui-designer.md and adopt this persona for our landing page review.
```

### Method 3: Using the Desktop App
Download the native [Agency Agents App](https://github.com/msitarzewski/agency-agents-app/releases/latest) on Mac, Windows, or Linux. It automatically installs and switches personas in Claude Code with a single click.
