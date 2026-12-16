---
name: Free Web AI Bridge
description: Run $0 prompts, upload images/docs, and extract replies from logged-in ChatGPT, Claude, Grok, Gemini, Google AI Studio, and Suno tabs in AntiGem WebView.
---

# Free $0 Web AI Automation Bridge

Use this plugin to talk to logged-in AI websites inside AntiGem's browser at $0 API cost.

## Workflow

1. Call `web_ai_session_check` first (`provider: "all"` or a specific provider with `open_if_missing: true`) to confirm the user is logged in and the composer is ready.
2. If login is required, ask the user to sign in on that browser tab (note: for Google login, keep mobile view mode active).
3. Use `web_ai_upload` to attach local images/documents silently if needed, then call `web_ai_ask` with `provider` and `prompt`.
4. If the reply is still generating when `web_ai_ask` returns `partial: true`, call `web_ai_read_reply` after a few seconds.
