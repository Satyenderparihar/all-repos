# FreeModel & Claude Desktop Setup Guide: 1 Million Free Tokens

> 🚀 **Complete Setup Guide for FreeModel AI Gateway with Claude Desktop & AntiGem IDE**

---

## 📌 Executive Summary
FreeModel (`freemodel.in`) provides an API gateway offering **1,000,000 free tokens** on sign-up (after Telegram verification) and **1,000,000 tokens per referral**. This guide explains how to connect it as a third-party inference gateway in Claude Desktop and other AI environments.

---

## ⚙️ Step-by-Step Instructions

### Step 1: Create Account
1. Open `https://freemodel.in` or registration link `https://freemodel.in/register`.
2. Sign up with your Google account.
3. Access your dashboard.

### Step 2: Telegram Verification
1. Click **"Verify with Telegram"** on the FreeModel dashboard.
2. Complete verification via the official verification bot.
3. Once verified, 1 Million tokens will be credited to your account.
> ⚠️ **Security Warning**: Never share your Telegram OTP, login code, or passwords with any bot.

### Step 3: Generate API Key
1. Go to **API Keys / Developer Settings** in FreeModel.
2. Click **"Create API Key"**.
3. Name your key (e.g., `Claude Desktop`).
4. Copy and store your key safely (`fm_...`).

### Step 4: Configure Claude Desktop (PC / Mac)
1. Install official Claude Desktop from `https://claude.ai/download`.
2. Open Claude Desktop, click Menu `☰` -> `Help` -> `Troubleshooting` -> `Enable Developer Mode`.
3. Restart Claude Desktop.
4. Go to **Developer Settings** -> **Third Party Inference**:
   - **Gateway Base URL**: `https://freemodel.in` (or `https://freemodel.in/v1`)
   - **API Key**: `[Your FreeModel API Key]`
   - **Gateway Auth Scheme**: `Bearer`
5. Save settings and restart Claude Desktop.

### Step 5: Android / AntiGem / Continue IDE Configuration
For mobile or VS Code / Continue environments, add to `config.json`:
```json
{
  "models": [
    {
      "title": "FreeModel Claude",
      "provider": "openai",
      "model": "claude-3-5-sonnet-20241022",
      "apiKey": "YOUR_FREEMODEL_API_KEY",
      "apiBase": "https://freemodel.in/v1"
    }
  ]
}
```

### Step 6: Refer & Earn
- Share your referral link from the **Referral / Invite** tab on the dashboard.
- Earn 1,000,000 additional tokens for each verified user.

---

## 🔒 Security & Privacy Notes
- FreeModel is a third-party aggregator, not an official Anthropic service.
- Do not transmit confidential, sensitive, or personal data through third-party proxies.
- Rate limits and eligible models are subject to provider terms.
