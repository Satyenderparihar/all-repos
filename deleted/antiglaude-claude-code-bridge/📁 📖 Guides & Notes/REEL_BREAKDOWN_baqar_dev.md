# 🎬 Instagram Reel Breakdown — `@baqar.dev` (Sayed Baqar Abbas)

## 📌 Reel Summary
- **Creator**: Sayed Baqar Abbas (`@baqar.dev`)
- **Upstream Repository Shown**: [`sksarvesh007/antiglaude`](https://github.com/sksarvesh007/antiglaude)
- **Video Claim & Hook**:
  - अगर आपके पास **Jio SIM** है और **Google Gemini Pro Youth Offer** (₹35,100 value free for 18 months) एक्टिवेटेड है, तो आप अपने Google Antigravity कोटा के ज़रिए **Claude Code CLI** को बिना अलग Anthropic API billing के चला सकते हैं।
  - **Daily Quota Shown in TUI**: **1,500 requests/day** (`claude-sonnet-4-6`, `claude-opus-4-6-thinking`, `gemini-3-flash`, `gemini-2.5-pro`).

## 🔄 Architecture Shown in the Reel
```
[Claude Code CLI]  ──(/v1/messages)──▶  [Antiglaude Local Proxy Server (127.0.0.1:8080)]  ──▶  [Google Antigravity / Cloud Code Quota]
```
1. **Local Proxy Server**: `antiglaude` पोर्ट `8080` पर एक local HTTP server शुरू करता है।
2. **Protocol Translation**: Claude Code CLI की Anthropic Messages API requests को Google Cloud Code / Gemini inference format में बदलता है।
3. **Model Picker (`/model`)**: `antiglaude setup-claude` चलाकर `~/.claude/settings.json` में `ANTHROPIC_BASE_URL=http://127.0.0.1:8080` और चारों मॉडल्स का `/model` मेनू सेट हो जाता है।
4. **Live TUI Dashboard**: `antiglaude tui` से daily quota, token count, latency, और request logs लाइव दिखते हैं।

## ⚠️ Critical Reality Check & Safety Disclaimer
- **Account Ban Risk**: Upstream README (`sksarvesh007/antiglaude`) खुद स्पष्ट चेतावनी देता है कि Google automated gateways और unofficial protocol proxies का उपयोग करने वाले accounts को detect, suspend या ban कर रहा है।
- **Golden Rule**: कभी भी अपना main Gmail, Jio-linked primary account, या office workspace account इसमें न जोड़ें — हमेशा एक **dedicated burner Google account** का ही उपयोग करें।
