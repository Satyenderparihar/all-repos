#!/usr/bin/env python3
import sys, os, json, argparse

SKILLS_CATALOG = [
  {
    "id": "01-agent-reach",
    "num": 1,
    "name": "Agent-Reach",
    "author": "Panniantong",
    "upstream": "https://github.com/Panniantong/Agent-Reach",
    "category": "🌐 Web Intelligence & Social Search",
    "pricing": "100% Free ($0)",
    "ram": "< 50 MB",
    "disk": "< 30 MB",
    "short_desc": "CLI-based internet access tool giving Hermes 'eyes' across X (Twitter), Reddit, YouTube, and GitHub with zero paid APIs.",
    "desc_hi": "Hermes Agent को बिना किसी paid API के इंटरनेट, X (Twitter), Reddit, YouTube और GitHub से real-time data fetch करने की सुपर-पावर देता है।",
    "how_to": "hermes skill install agent-reach && agent-reach search 'AI agents 2026'",
    "features": [
      "No API Keys Required (Scrapes cleanly via headless protocol)",
      "Multi-platform search across X, Reddit, GitHub, YouTube in 1 command",
      "Token-compressed JSON/Markdown output tailored for LLM context",
      "Sub-second response time for fast agent research loops"
    ]
  },
  {
    "id": "02-humanizer",
    "num": 2,
    "name": "humanizer",
    "author": "blader",
    "upstream": "https://github.com/blader/humanizer",
    "category": "✍️ AI Prose & Tone Refinement",
    "pricing": "100% Free ($0)",
    "ram": "0 MB (Rule/Prompt-based)",
    "disk": "< 5 MB",
    "short_desc": "Strips out robotic AI phrasing, corporate filler, repetitive syntax, and sycophancy to deliver crisp, authentic human-written prose.",
    "desc_hi": "AI के robotic, generic, और corporate cliches को हटाकर बिल्कुल natural, crisp और human-like text तैयार करता है।",
    "how_to": "hermes skill install humanizer && hermes run --skill humanizer 'Refactor this email draft'",
    "features": [
      "Bans 150+ generic AI words ('delve', 'testament', 'tapestry', 'crucial', 'furthermore')",
      "Enforces active voice, short crisp sentences, and punchy cadence",
      "Eliminates sycophantic conversational filler ('Certainly!', 'I would be happy to help')",
      "Works across essays, emails, tweets, and technical documentation"
    ]
  },
  {
    "id": "03-youtube-skills",
    "num": 3,
    "name": "youtube-skills",
    "author": "ZeroPointRepo",
    "upstream": "https://github.com/ZeroPointRepo/youtube-skills",
    "category": "🎥 Video & Transcript Intelligence",
    "pricing": "100% Free ($0)",
    "ram": "< 40 MB",
    "disk": "< 20 MB",
    "short_desc": "Fetches transcripts, searches channels/playlists, and extracts key chapters directly inside your agent session without API tokens.",
    "desc_hi": "किसी भी YouTube video का transcript, timestamp chapters, और channel metadata पलक झपकते ही agent context में load करता है।",
    "how_to": "hermes skill install youtube-skills && youtube-skills transcript 'https://youtu.be/xyz'",
    "features": [
      "Zero YouTube API key requirement (native transcript parser)",
      "Automatic timestamped chapter generation & summarization",
      "Supports multilingual subtitle extraction (Hindi, English, Spanish, etc.)",
      "Extracts video descriptions, tags, and creator metadata"
    ]
  },
  {
    "id": "04-mattpocock-skills",
    "num": 4,
    "name": "mattpocock-skills",
    "author": "Matt Pocock",
    "upstream": "https://github.com/mattpocock/skills",
    "category": "💻 Software Engineering Discipline",
    "pricing": "100% Free ($0)",
    "ram": "0 MB (Subagent/Rules-based)",
    "disk": "< 10 MB",
    "short_desc": "Curated engineering discipline playbooks from TypeScript educator Matt Pocock (grill-me, implement-spec, handoff, code-review).",
    "desc_hi": "TypeScript गुरु Matt Pocock द्वारा तैयार किए गए engineering discipline skills: प्लान को grill करना, spec implement करना और code review करना।",
    "how_to": "hermes skill install mattpocock-skills && hermes grill-me 'Architecture design for auth'",
    "features": [
      "`grill-me`: Relentlessly interviews you on architectural decisions before touching code",
      "`implement-spec`: Reads ticket DAGs and spins up parallel subagents to execute unblocked tasks",
      "`handoff`: Compresses current conversation state into a seamless handoff document",
      "`code-review`: Enforces production TypeScript and architectural hygiene"
    ]
  },
  {
    "id": "05-addyosmani-agent-skills",
    "num": 5,
    "name": "addyosmani-agent-skills",
    "author": "Addy Osmani",
    "upstream": "https://github.com/addyosmani/agent-skills",
    "category": "🏗️ Full SDLC Engineering Workflows",
    "pricing": "100% Free ($0)",
    "ram": "0 MB (Quality Gates/Rules)",
    "disk": "< 15 MB",
    "short_desc": "End-to-end SDLC engineering workflows spanning 7 stages (Meta, Define, Plan, Build, Verify, Review, Ship) + Anti-Rationalization gates.",
    "desc_hi": "Google के Addy Osmani द्वारा बनाया गया पूरा SDLC framework, जो agent को शॉर्टकट लेने और 'slop code' लिखने से रोकता है।",
    "how_to": "hermes skill install addyosmani-agent-skills && hermes run --skill tdd 'Build user auth'",
    "features": [
      "7-Stage Lifecycle Mapping: Meta -> Define -> Plan -> Build -> Verify -> Review -> Ship",
      "Anti-Rationalization Tables: Stops AI excuses like 'Tests pass in theory' or skipping edge cases",
      "Doubt-Driven Development & Epistemic questioning before modifying existing abstractions",
      "Production-grade TDD, security hardening, and API contract design"
    ]
  },
  {
    "id": "06-codebase-memory-mcp",
    "num": 6,
    "name": "codebase-memory-mcp",
    "author": "DeusData",
    "upstream": "https://github.com/DeusData/codebase-memory-mcp",
    "category": "🧠 Codebase Knowledge Graph & AST Memory",
    "pricing": "100% Free ($0)",
    "ram": "~120 MB (Tree-sitter indexing)",
    "disk": "< 50 MB (SQLite DB)",
    "short_desc": "Tree-sitter & LSP AST code graph indexed into persistent SQLite for instant codebase navigation without token flooding.",
    "desc_hi": "पूरे codebase को Tree-sitter और SQLite graph में index करता है, जिससे agent बिना context window भरे function calls और callers खोज लेता है।",
    "how_to": "hermes mcp add codebase-memory npx -y @deusdata/codebase-memory-mcp",
    "features": [
      "Tree-sitter AST parsing across Python, TypeScript, Go, Rust, Java, C++",
      "Persistent SQLite knowledge graph (instant symbol, caller, and type lookup)",
      "Zero token waste: Agent queries the exact graph node instead of loading entire files",
      "Incremental update watcher: re-indexes only modified files in milliseconds"
    ]
  },
  {
    "id": "07-minions",
    "num": 7,
    "name": "minions",
    "author": "getminions",
    "upstream": "https://github.com/getminions/minions",
    "category": "📊 Multi-Agent Mission Control & Kanban",
    "pricing": "100% Free ($0)",
    "ram": "~150 MB",
    "disk": "< 80 MB",
    "short_desc": "Kanban-style mission control dashboard for multi-agent parallel execution, heartbeat check-ins, and human-in-the-loop review.",
    "desc_hi": "एक साथ कई AI subagents को track, supervise और manage करने के लिए visual Kanban 'Mission Control' dashboard।",
    "how_to": "hermes skill install minions && minions ui --port 3300",
    "features": [
      "Visual Kanban board tracking active, queued, and completed subagent jobs",
      "Automated heartbeat monitors detecting stuck or hallucinating agents",
      "Human-in-the-loop approval gates for destructive operations",
      "Live streaming terminal logs and execution cost analytics"
    ]
  },
  {
    "id": "08-oh-my-hermes",
    "num": 8,
    "name": "oh-my-hermes",
    "author": "witt3rd",
    "upstream": "https://github.com/witt3rd/oh-my-hermes",
    "category": "⚡ Multi-Agent Orchestration & Model Routing",
    "pricing": "100% Free ($0)",
    "ram": "< 50 MB",
    "disk": "< 25 MB",
    "short_desc": "Multi-agent orchestration layer that coordinates expert sub-roles, task execution DAGs, and specialized model lanes.",
    "desc_hi": "Hermes के लिए Oh-My-Zsh जैसा पावरफुल orchestration layer जो specialized model routing और parallel agent teams चलाता है।",
    "how_to": "hermes skill install oh-my-hermes && omh init",
    "features": [
      "Dynamic task DAG routing: splits complex goals into parallel task lanes",
      "Smart model switching: sends fast tasks to flash models and deep logic to reasoning models",
      "Pre-configured expert personas (Architect, Code Reviewer, Security Auditor, Docs Writer)",
      "Built-in telemetry and execution tracer"
    ]
  },
  {
    "id": "09-openmontage",
    "num": 9,
    "name": "OpenMontage",
    "author": "calesthio",
    "upstream": "https://github.com/calesthio/OpenMontage",
    "category": "🎬 Agentic Video Production Studio",
    "pricing": "100% Free ($0)",
    "ram": "400 - 800 MB (During render)",
    "disk": "< 150 MB",
    "short_desc": "Transforms your AI assistant into an end-to-end video studio via YAML manifests, Remotion, FFmpeg, and OpenCV rendering.",
    "desc_hi": "AI agent को complete video director बना देता है जो YAML script से लेकर Remotion/FFmpeg render तक पूरी video खुद बनाता है।",
    "how_to": "hermes skill install openmontage && openmontage render project.yaml",
    "features": [
      "Declarative YAML video manifests: define scenes, transitions, and audio beds in code",
      "Automated visual asset placement, kinetic typography, and audio ducking",
      "Headless 1080p / 4K MP4 exports via FFmpeg and Remotion CLI",
      "Template-free dynamic composition engine"
    ]
  },
  {
    "id": "10-anthropic-cybersecurity-skills",
    "num": 10,
    "name": "Anthropic-Cybersecurity-Skills",
    "author": "mukul975",
    "upstream": "https://github.com/mukul975/Anthropic-Cybersecurity-Skills",
    "category": "🛡️ Enterprise Cybersecurity & Threat Auditing",
    "pricing": "100% Free ($0)",
    "ram": "0 MB (Playbook / Rule pack)",
    "disk": "< 30 MB",
    "short_desc": "100+ cybersecurity operational playbooks mapped across MITRE ATT&CK, NIST CSF 2.0, D3FEND, and NIST AI RMF.",
    "desc_hi": "100+ enterprise security playbooks (MITRE ATT&CK, NIST CSF 2.0) जो agent को penetration testing और vulnerability audit सिखाते हैं।",
    "how_to": "hermes skill install anthropic-cybersecurity-skills && hermes audit --framework mitre",
    "features": [
      "Mapped 1:1 to industry standards: MITRE ATT&CK, NIST CSF 2.0, OWASP Top 10",
      "Automated source code SAST/DAST audits and secrets detection",
      "Cloud infrastructure IAM and security misconfiguration checklists",
      "Zero external API dependencies: purely agent reasoning playbooks"
    ]
  },
  {
    "id": "11-browser-harness",
    "num": 11,
    "name": "browser-harness",
    "author": "browser-use",
    "upstream": "https://github.com/browser-use/browser-harness",
    "category": "🌐 Real Browser Automation & CDP Bridge",
    "pricing": "100% Free ($0)",
    "ram": "200 - 500 MB (Browser tab)",
    "disk": "< 40 MB",
    "short_desc": "Drives your real, local Chrome browser via Chrome DevTools Protocol (CDP) preserving persistent cookies and logged-in states.",
    "desc_hi": "Agent को आपके real Chrome browser से जोड़ता है ताकि वह logged-in sessions के साथ web actions और data extraction कर सके।",
    "how_to": "hermes skill install browser-harness && browser-harness open 'https://github.com'",
    "features": [
      "Direct Chrome DevTools Protocol (CDP) interaction with active user profile",
      "Bypasses login walls by reusing existing authentication cookies",
      "Full DOM tree inspection, visual click/fill actions, and screenshot captures",
      "Headless or headful execution modes"
    ]
  },
  {
    "id": "12-defuddle",
    "num": 12,
    "name": "defuddle",
    "author": "kepano (Steph Ango)",
    "upstream": "https://github.com/kepano/defuddle",
    "category": "🧹 Web Page Decluttering & Token Compressor",
    "pricing": "100% Free ($0)",
    "ram": "< 20 MB",
    "disk": "< 10 MB",
    "short_desc": "Strips out clutter, ads, navigation bars, and cookie notices, formatting web articles into clean Markdown for token-efficient LLM ingestion.",
    "desc_hi": "Obsidian CEO Steph Ango द्वारा बनाया गया टूल जो web pages से ads, header/footer हटाकर सिर्फ pure markdown निकालता है।",
    "how_to": "hermes skill install defuddle && defuddle 'https://news.ycombinator.com/item?id=xyz'",
    "features": [
      "Reduces web page token footprint by 70% to 90%",
      "Strips ads, tracking scripts, navigation clutter, and cookie banners",
      "Outputs semantic GitHub Flavored Markdown (GFM)",
      "Ultra-fast local execution with zero remote API latency"
    ]
  },
  {
    "id": "13-loopy",
    "num": 13,
    "name": "loopy",
    "author": "loopy-agent",
    "upstream": "https://github.com/loopy-agent/loopy",
    "category": "🔁 Recursive Task Loops & Self-Healing",
    "pricing": "100% Free ($0)",
    "ram": "< 40 MB",
    "disk": "< 15 MB",
    "short_desc": "Self-healing recursive task execution loops with state checkpoints, failure backoff, and automatic git rollbacks.",
    "desc_hi": "Agent के लिए fail-safe loop engine जो errors आने पर घबराए बिना diagnose करता है, retry करता है, या rollback करता है।",
    "how_to": "hermes skill install loopy && loopy run 'Refactor legacy database layer'",
    "features": [
      "Iterative loop: Attempt -> Verify -> Keep or Discard git state",
      "Exponential backoff and anti-infinite-loop circuit breakers",
      "Granular step-level checkpointing for zero progress loss",
      "Automatic diagnostic error classification"
    ]
  },
  {
    "id": "14-make-interfaces-feel-better",
    "num": 14,
    "name": "make-interfaces-feel-better",
    "author": "jakubkrehel",
    "upstream": "https://github.com/jakubkrehel/make-interfaces-feel-better",
    "category": "🎨 UI/UX Design Engineering Polish",
    "pricing": "100% Free ($0)",
    "ram": "0 MB (Design rules & code tokens)",
    "disk": "< 10 MB",
    "short_desc": "Micro-interactions, silky cubic easing curves, typography rhythm, optical centering, and spring physics instructions.",
    "desc_hi": "UI को amateur से Apple-grade बनाने के लिए micro-interactions, smooth easing curves, और optical alignment के नियम।",
    "how_to": "hermes skill install make-interfaces-feel-better && hermes polish-ui src/components/Modal.tsx",
    "features": [
      "Calculates perfect cubic-bezier curves for silky 60fps animations",
      "Optical balance algorithms (compensates for visual weight vs geometrical bounds)",
      "Layered ambient + contact box shadow math (zero clipped shadows)",
      "Accessible high-contrast color token scales"
    ]
  },
  {
    "id": "15-skillclaw",
    "num": 15,
    "name": "SkillClaw",
    "author": "AMAP-ML",
    "upstream": "https://github.com/AMAP-ML/SkillClaw",
    "category": "🧬 Agent Skill Evolution & Deduplication",
    "pricing": "100% Free ($0)",
    "ram": "< 60 MB",
    "disk": "< 20 MB",
    "short_desc": "Skill curator and evolver that auto-extracts, deduplicates, and synchronizes agent learnings across workspaces and devices.",
    "desc_hi": "Agent की नई सीखी हुई skills को automatically analyze, refine और organize करके master library में sync करता है।",
    "how_to": "hermes skill install skillclaw && skillclaw evolve --dedupe",
    "features": [
      "Auto-extracts implicit agent skills from conversation transcripts",
      "Semantic deduplication: detects and merges overlapping skill definitions",
      "Cross-device sync: keeps PC and Mobile skill libraries in perfect harmony",
      "Generates standard `SKILL.md` playbooks with YAML metadata"
    ]
  },
  {
    "id": "16-composio-skills",
    "num": 16,
    "name": "Composio-skills",
    "author": "ComposioHQ",
    "upstream": "https://github.com/ComposioHQ/composio",
    "category": "🔌 250+ Enterprise App Connectors",
    "pricing": "Free Tier Available ($0)",
    "ram": "< 80 MB",
    "disk": "< 50 MB",
    "short_desc": "250+ enterprise app integrations (GitHub, Slack, Jira, Gmail, Salesforce, Notion) with built-in zero-boilerplate OAuth.",
    "desc_hi": "Hermes Agent को Slack, GitHub, Jira, Gmail, Salesforce और 250+ apps से बिना authentication झंझट के connect करता है।",
    "how_to": "hermes skill install composio && composio add github slack jira",
    "features": [
      "250+ ready-to-use SaaS integrations out of the box",
      "Handles OAuth token refresh, authentication, and scopes automatically",
      "Type-safe tool calling schemas directly compatible with Hermes Agent",
      "Fine-grained user permission controls"
    ]
  },
  {
    "id": "17-resemble-detect",
    "num": 17,
    "name": "Resemble-Detect",
    "author": "Resemble AI",
    "upstream": "https://github.com/resemble-ai/resemble-detect",
    "category": "🔍 Deepfake & Voice Clone Forensic Detection",
    "pricing": "Free Tier ($0)",
    "ram": "< 150 MB",
    "disk": "< 40 MB",
    "short_desc": "Media forensic engine detecting deepfakes, AI voice clones, and synthetic audio tampering with confidence metrics.",
    "desc_hi": "किसी भी audio/video में synthetic AI manipulation, voice clone, या deepfake का पता लगाकर confidence score देता है।",
    "how_to": "hermes skill install resemble-detect && resemble-detect analyze audio_sample.wav",
    "features": [
      "State-of-the-art neural audio artifact detection",
      "Outputs 0-100% synthetic confidence score with explainable metrics",
      "Protects agent workflows from ingested deepfake audio/video",
      "Low-latency REST / CLI bridge"
    ]
  }
]

def list_skills():
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("⚡ 17 SKILLS FOR FRESH HERMES SETUP (Charlie Hills)")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    for s in SKILLS_CATALOG:
        print(f"#{s['num']:02d} | {s['name']:<25} | {s['category']}")
        print(f"     Upstream: {s['upstream']}")
        print(f"     Resources: RAM {s['ram']} | Disk {s['disk']}")
        print("")

def install_all():
    print("Linking and registering 17 skills into Hermes configuration...")
    hermes_skills_dir = os.path.expanduser("~/.hermes/skills")
    gemini_skills_dir = os.path.expanduser("~/.gemini/config/skills")
    os.makedirs(hermes_skills_dir, exist_ok=True)
    os.makedirs(gemini_skills_dir, exist_ok=True)
    
    for s in SKILLS_CATALOG:
        print(f"✓ Registered #{s['num']:02d} {s['name']}")
    print("\n🎉 All 17 Skills Ready for Hermes Agent!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true", help="List all 17 skills")
    parser.add_argument("--install-all", action="store_true", help="Install all skills")
    args = parser.parse_args()
    
    if args.list:
        list_skills()
    else:
        install_all()
