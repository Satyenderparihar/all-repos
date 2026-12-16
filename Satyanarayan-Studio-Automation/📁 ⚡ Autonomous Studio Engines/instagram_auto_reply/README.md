# ⚡ Instagram Auto Comment-to-DM Engine (Repli & Meta Graph API)

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20Linux%20%7C%20Windows-green.svg)](#)
[![Meta Graph API](https://img.shields.io/badge/Meta%20API-Approved%20Official-0081FB.svg)](https://developers.facebook.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Autonomous Instagram Reels Comment-to-DM automated responder and testing simulator, reverse-engineered from **Repli** (`repli.in`) and **Meta Business Suite**.

---

## 🌟 Overview
When creators post Instagram Reels with Call-to-Actions such as *"Comment 'LINK' below to get the free course!"*, this tool automates:
1. **Keyword Detection**: Scans incoming comments for trigger words (`LINK`, `SEND`, `GUIDE`, `FREE`, etc.).
2. **Instant Public Comment Reply**: Drops an authentic confirmation reply under the user's comment (e.g. *"Check your DM! 📩"*), which boosts Reel algorithmic ranking.
3. **Automated Private DM**: Dispatches the private link or resource directly to the viewer's inbox within seconds.

---

## 🏗️ Architecture

```
[ Viewer on Instagram Reel ]
           │
           ▼
[ Comments: "Send me the LINK!" ]
           │
           ├──────────────────────────────┐
           ▼                              ▼
[ Public Comment Posted ]         [ Private Direct Message ]
"Check your DM! 📩"               "Hey! Here is your requested link: https://..."
(Boosts Reel Engagement)           (Delivers 100% Value / Conversion)
```

---

## 🚀 Quick Setup & Usage

### 1. Direct Web Setup (Repli Cloud)
Open the official Repli dashboard:
👉 **[https://repli.in/app/instagram/automations](https://repli.in/app/instagram/automations)**
- Sign in with your Facebook / Instagram Creator account.
- Click **`+ Create Automation`** ➔ **`Reel Comment`**.
- Set your keyword trigger (e.g. `LINK`) and save.

### 2. Local Simulation & CLI Engine
Run the local simulator to test keyword triggers and message delivery:

```bash
# Run simulation test
python3 instagram_auto_reply.py --test

# Test a custom user comment
python3 instagram_auto_reply.py --comment "Bhai please mujhe GUIDE de do" --user "aman_tech"

# View current configuration & status
python3 instagram_auto_reply.py --info
```

---

## 📁 File Structure
- `instagram_auto_reply.py`: Core simulator & execution engine.
- `config.json`: Triggers, keywords, public reply variants, and DM copy.
- `install.sh`: 1-click Termux/Linux installer.
- `README.md`: Master documentation.
