# 📖 Antiglaude Master Reference Guide

## 1. Key CLI Commands
| Command | Purpose |
|---|---|
| `antiglaude start` | Start local FastAPI/Uvicorn proxy gateway on `http://127.0.0.1:8080` |
| `antiglaude tui` | Launch interactive Terminal Control Panel (quota, models, logs) |
| `antiglaude setup-claude` | Configure `~/.claude/settings.json` with bridge URL & `/model` picker |
| `antiglaude status` | Inspect discovered Antigravity state DBs, OAuth token, tier & server health |
| `antiglaude claude` | Launch Claude Code CLI directly routed through the bridge |
| `antiglaude daemon install` | Install macOS `launchd` background daemon |
| `antigravity-observer` | Run Antigravity IDE observability collector & web dashboard |

## 2. Supported Models
| Model ID | Target Backend | Best For |
|---|---|---|
| `claude-sonnet-4-6` | Claude 3.7 Sonnet (Thinking) | Primary agentic coding & tool calling |
| `claude-opus-4-6-thinking` | Claude 3 Opus (Thinking) | Deep reasoning, architecture, math |
| `gemini-3-flash` | Gemini 3 Flash | Ultra-fast low-latency tasks |
| `gemini-2.5-pro` | Gemini 2.5 Pro | Large context analysis |

## 3. OpenAI-Compatible Endpoint (`/v1/chat/completions`)
Any OpenAI SDK tool (LangChain, CrewAI, Cursor, Continue.dev) can point to:
- `base_url`: `http://127.0.0.1:8080/v1`
- `api_key`: `sk-antiglaude` (dummy placeholder)
