# ⚡ 32 Essential GitHub Repos & Agentic Skills for Claude Code

<div align="center">

![Open Source](https://img.shields.io/badge/Open--Source-100%25%20Verified-brightgreen?style=for-the-badge&logo=github)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows%20%7C%20Android%20Termux-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)
![Claude Code Ready](https://img.shields.io/badge/Claude%20Code-v1.0%2B-orange?style=for-the-badge&logo=anthropic)
![MCP Support](https://img.shields.io/badge/MCP-Native%20Compatible-red?style=for-the-badge)

**A definitive, battle-tested master toolkit containing all 32 curated GitHub repositories, open-source plugins, and agentic skills designed to 10x your Claude Code, Antigravity CLI, and AI coding agent workflows.**

*Extracted and reverse-engineered from viral developer case study ([Instagram Reel Breakdown by @kdramnath_](docs/REEL_ANALYSIS.md)).*

[Comparison Matrix](#-full-32-tools-master-matrix) • [Architecture Flow](#-architecture--skill-stack) • [Top Categories](#-the-5-core-pillars) • [1-Click Install](#-1-click-reproducible-installation)

</div>

---

## 🏛️ Architecture & Skill Stack

```mermaid
graph TD
    User["👨‍💻 Developer / Engineer"] --> CLI["💻 Claude Code / Antigravity CLI"]
    
    subgraph "Level 1: Token & Context Optimization"
        CLI --> Context["🌐 Docs & Cache: Context7, Repomix"]
        CLI --> Comp["📉 Compression: Headroom, RTK, Caveman"]
    end

    subgraph "Level 2: Memory & Execution Control"
        CLI --> Mem["💾 Persistent Memory: Claude-Mem, Beads"]
        CLI --> Plan["📋 Crash-Proof Planning: Planning-with-Files, Vibe-Kanban"]
    end

    subgraph "Level 3: Engineering Discipline & Taste"
        CLI --> Eng["🧠 Rigor: Superpowers, Karpathy, Ponytail, Matt Pocock"]
        CLI --> Design["🎨 Taste: Taste-Skill, UI-UX-Pro-Max"]
    end

    subgraph "Level 4: Tooling & External Connectivity"
        CLI --> MCP["🔌 MCP Servers: Playwright, GitHub, Serena, Graphify, Firecrawl"]
        CLI --> Router["🔀 Orchestration: Claude-Code-Router, Claude-HUD, CC-Switch, GStack"]
    end

    subgraph "Level 5: Global Repositories & Knowledge"
        CLI --> Vault["⭐ Curated Vaults: Awesome-Claude-Code, Awesome-MCP, ECC, Wshobson"]
    end
```

---

## 📊 Full 32 Tools Master Matrix

| # | Tool / Repository | Category | Superpower | 1-Click Install Command |
|---|-------------------|----------|------------|-------------------------|
| **01** | [**upstash/context7**](https://github.com/upstash/context7) | 🌐 Docs & Live Context | Fetches live, version-specific library docs directly into context. Eliminates hallucinated APIs. | `npx ctx7 setup --claude` |
| **02** | [**obra/superpowers**](https://github.com/obra/superpowers) | 🧠 Engineering Rigor | Complete development methodology: strict TDD, systematic debugging, pre-planning, and review. | `npx skills add obra/superpowers` |
| **03** | [**thedotmack/claude-mem**](https://github.com/thedotmack/claude-mem) | 💾 Persistent Memory | Session-to-session memory capture: automatically persists architecture decisions & learnings. | `npx skills add thedotmack/claude-mem` |
| **04** | [**microsoft/playwright-mcp**](https://github.com/microsoft/playwright-mcp) | 🎭 Browser Automation | Official Playwright Model Context Protocol server for end-to-end browser testing and web scraping. | `npx @modelcontextprotocol/server-playwright` |
| **05** | [**yamadashy/repomix**](https://github.com/yamadashy/repomix) | 📦 Context Packaging | Compresses entire multi-file codebases into a clean, token-efficient XML/Markdown pack for LLMs. | `npx repomix` |
| **06** | [**anthropics/skills**](https://github.com/anthropics/skills) | 🎯 Core Skills Hub | Anthropic's official public repository for standard Claude Agent Skills. | `npx skills add anthropics/skills` |
| **07** | [**oraios/serena**](https://github.com/oraios/serena) | 🛠️ Coding IDE MCP | Semantic retrieval, AST navigation, and surgical code editing toolkit for agent autonomy. | MCP Config integration |
| **08** | [**musistudio/claude-code-router**](https://github.com/musistudio/claude-code-router) | 🔀 Model Routing | Unified local control plane routing across models, fusing capabilities, and managing proxies. | `npm i -g claude-code-router` |
| **09** | [**affaan-m/ECC**](https://github.com/affaan-m/ECC) | ⚡ Harness Optimizer | Everything Claude Code: performance harness optimization, instincts, memory, and security gates. | `git clone https://github.com/affaan-m/ECC` |
| **10** | [**firecrawl/firecrawl**](https://github.com/firecrawl/firecrawl) | 🕷️ Clean Web Crawl | Converts complex dynamic websites and documentation into clean, structured Markdown for agents. | `npm install firecrawl` |
| **11** | [**OthmanAdi/planning-with-files**](https://github.com/OthmanAdi/planning-with-files) | 📋 Crash-Proof Planning | File-based planning protocol allowing agents to resume interrupted long-running multi-day tasks. | `npx skills add OthmanAdi/planning-with-files` |
| **12** | [**github/github-mcp-server**](https://github.com/github/github-mcp-server) | 🐙 GitHub Integration | GitHub's official MCP server for PR creation, issue triage, branch management, and commit audit. | Official MCP Config |
| **13** | [**nextlevelbuilder/ui-ux-pro-max-skill**](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 🎨 UI/UX Intelligence | Design system engine injecting multi-platform UI/UX guidelines, component states, and palettes. | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill` |
| **14** | [**gastownhall/beads**](https://github.com/gastownhall/beads) | 🧵 Micro-Issue Tracker | Lightweight in-repo issue and memory tracker keeping coding agents aligned on active tasks. | `npx skills add gastownhall/beads` |
| **15** | [**multica-ai/andrej-karpathy-skills**](https://github.com/multica-ai/andrej-karpathy-skills) | 🧑‍💻 Persona & Rules | Single CLAUDE.md distilled from Andrej Karpathy's viral AI programming observations and habits. | Copy `CLAUDE.md` to workspace root |
| **16** | [**BloopAI/vibe-kanban**](https://github.com/BloopAI/vibe-kanban) | 📊 Visual Workflows | Visual agent kanban interface: coordinate multiple agent tasks 10x faster visually. | `npm i -g vibe-kanban` |
| **17** | [**garrytan/gstack**](https://github.com/garrytan/gstack) | 💼 Startup Execution | Garry Tan's exact 23-tool Claude Code setup (acting as virtual CEO, Designer, Eng Manager, QA). | `npx skills add garrytan/gstack` |
| **18** | [**farion1231/cc-switch**](https://github.com/farion1231/cc-switch) | 🖥️ Desktop Multi-Agent | Cross-platform desktop interface for Claude Code, Codex, OpenCode, and DeepSeek environments. | `git clone https://github.com/farion1231/cc-switch` |
| **19** | [**Leonxlnx/taste-skill**](https://github.com/Leonxlnx/taste-skill) | 🖌️ Aesthetic Art Direction | Eradicates template 'AI slop' by dealing typography rules, real photography, and bespoke CSS. | `npx skills add Leonxlnx/taste-skill` |
| **20** | [**jarrodwatts/claude-hud**](https://github.com/jarrodwatts/claude-hud) | 📟 Real-Time Status HUD | Terminal HUD displaying active context window percentage, tool calls, background workers, and costs. | `/plugin install claude-hud` |
| **21** | [**mattpocock/skills**](https://github.com/mattpocock/skills) | ⚡ TypeScript Engineering | Matt Pocock's senior engineer skill suite (TypeScript refactoring, modern APIs, tests). | `npx skills add mattpocock/skills` |
| **22** | [**Graphify-Labs/graphify**](https://github.com/Graphify-Labs/graphify) | 🕸️ Codebase Knowledge Graph | Transforms codebases, database schemas, and documentation into a queryable knowledge graph. | `pip install graphify` |
| **23** | [**wshobson/agents**](https://github.com/wshobson/agents) | 🤖 Agent & Slash Vault | Massive library of production slash commands, subagents, and workflows across major agent CLIs. | `npx skills add wshobson/agents` |
| **24** | [**headroomlabs-ai/headroom**](https://github.com/headroomlabs-ai/headroom) | 📉 Context Compressor | Compression proxy stripping repetitive terminal logs and raw JSON payloads before hitting context. | `pipx install "headroom-ai[all]"` |
| **25** | [**JuliusBrussee/caveman**](https://github.com/JuliusBrussee/caveman) | 🪨 Extreme Token Thrift | Slashes ~65% of tokens by forcing ultra-terse, high-density responses ('why use many token when few do'). | `npx skills add JuliusBrussee/caveman` |
| **26** | [**rtk-ai/rtk**](https://github.com/rtk-ai/rtk) | 🦀 Rust Dev Proxy | Rust-compiled binary proxy cutting LLM token usage by 60–90% on common CLI commands (`git`, `ls`, `npm`). | `cargo install rtk` |
| **27** | [**DietrichGebert/ponytail**](https://github.com/DietrichGebert/ponytail) | 🛋️ Lazy Senior Engineer | Enforces minimalistic architectural discipline ('The best code is the code you never wrote'). | `npx skills add DietrichGebert/ponytail` |
| **28** | [**anthropics/claude-plugins-official**](https://github.com/anthropics/claude-plugins-official) | 🔌 Official Plugins Catalog | Anthropic-vetted directory of native plugins, commands, and secure tool integrations. | `/plugin` inside Claude Code |
| **29** | [**x1xhlol/system-prompts-and-models**](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | 🔍 Prompt Architecture | Leaked and reverse-engineered system prompts from premier AI developer tools for inspiration. | Clone & explore |
| **30** | [**hesreallyhim/awesome-claude-code**](https://github.com/hesreallyhim/awesome-claude-code) | ⭐ Curated Ecosystem Hub | Hand-curated directory of the finest workflows, plugins, scripts, and cheatsheets for Claude Code. | Star & bookmark |
| **31** | [**punkpeye/awesome-mcp-servers**](https://github.com/punkpeye/awesome-mcp-servers) | 🔌 Master MCP Catalog | The most complete index of community and official Model Context Protocol servers in existence. | Star & explore |
| **32** | [**ComposioHQ/awesome-claude-skills**](https://github.com/ComposioHQ/awesome-claude-skills) | 🏆 Master Skills Directory | Comprehensive directory of tested skills, integrations, and automation playbooks for Claude. | Star & explore |

---

## 🎯 The 5 Core Pillars

### 1. Token & Context Window Optimization
- **Problem**: Long development sessions bloat the 200k context window with gigabytes of repetitive command logs, JSON dumps, and outdated library docs.
- **Solution**: 
  - `Context7` injects live, verified library versions so Claude never invents deprecated methods.
  - `RTK` + `Headroom` strip shell output down to the essential tokens before transmitting to Anthropic.
  - `Caveman` enforces terse, ultra-dense prose, saving up to 65% on output tokens.
  - `Repomix` bundles source directories into clean, structured packs with minimal noise.

### 2. Long-Term Memory & Crash-Proof Planning
- **Problem**: Agents lose context after closing terminal or restarting sessions, requiring complete re-explanation.
- **Solution**:
  - `Claude-Mem` captures lessons, user preferences, and project structure across every turn.
  - `Planning-with-Files` writes verifiable markdown milestones (`PLAN.md`, `TASK.md`) directly on disk so crashes can resume with zero lost progress.
  - `Beads` handles lightweight issue dependencies right in your repository.

### 3. Senior Engineering Rigor & Anti-Slop Design
- **Problem**: AI code generation often takes shortcuts, skips tests, invents convoluted architectures, or outputs generic bootstrap layouts.
- **Solution**:
  - `Superpowers` enforces Test-Driven Development (TDD) and systematic debugging before code changes.
  - `Ponytail` and `Karpathy-Skills` force the agent to reject boilerplate and write concise, maintainable code.
  - `Taste-Skill` and `UI-UX-Pro-Max` provide art direction, real typography, and human design sensibilities.

### 4. Native Tooling & MCP Ecosystem
- **Problem**: CLI agents are trapped in pure text without real browser inspection, GitHub operations, or codebase graphs.
- **Solution**:
  - `Playwright MCP` enables live headless browser verification and visual auditing.
  - `GitHub MCP` manages PRs, branch pushes, and issue discussions directly from Claude Code.
  - `Graphify` parses schemas, configs, and relationships into an interactive knowledge graph.
  - `Firecrawl` extracts clean Markdown from any documentation or web portal.

### 5. Orchestration & Control Planes
- **Problem**: Managing multi-agent swarms, rate limits, and model switching manually is frustrating.
- **Solution**:
  - `Claude-Code-Router` and `CC-Switch` let you switch between Claude, DeepSeek, and local models.
  - `Claude-HUD` displays real-time token cost, active tools, and background subagent status.
  - `GStack` brings Garry Tan's tested startup roles directly to your CLI.

---

## 🚀 1-Click Reproducible Installation

### On Linux / macOS / Android Termux
```bash
git clone https://github.com/Satyenderparihar/32-claude-code-skills-and-repos.git
cd 32-claude-code-skills-and-repos
chmod +x install.sh
./install.sh
```

### On Windows (Command Prompt or PowerShell)
```cmd
git clone https://github.com/Satyenderparihar/32-claude-code-skills-and-repos.git
cd 32-claude-code-skills-and-repos
install.bat
```

### Interactive Python Installer
```bash
python scripts/quick_install.py
```
*(Lets you choose between: `1. All 32 Tools`, `2. Token Savers Only`, `3. Senior Dev Stack`, `4. Frontend Design Stack`, `5. MCP Servers Only`)*

---

## 📜 License & Credits
- **Curated By**: Satyanarayan Mobile Studio Engine & [Satyender Parihar](https://github.com/Satyenderparihar).
- **Original Case Study**: Kishan Dave Ramnath ([@kdramnath_](https://www.instagram.com/reel/DfqIoikAoMP/)).
- **License**: [MIT License](LICENSE) — Free to use, adapt, and share across all open-source workflows.
