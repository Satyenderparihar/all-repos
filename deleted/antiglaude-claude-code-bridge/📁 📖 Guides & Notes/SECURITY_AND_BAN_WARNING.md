# ⚠️ Security & Account Suspension Warning

> **From Upstream `sksarvesh007/antiglaude` README:**
> **Use at your own risk**: Google has been actively detecting, suspending, and banning accounts using automated gateways and unofficial protocol proxies. Do not connect your primary personal or workplace Google account. Always use a dedicated burner account. You assume full responsibility for any account actions, quota limits, or service terminations.

## Safe Usage Checklist
1. **Use a Burner Account Only**: Never sign in to Antigravity IDE or export refresh tokens from your main Gmail/Drive/YouTube/Jio primary Google account.
2. **Localhost Isolation**: The bridge binds to `127.0.0.1:8080` only. Never expose port `8080` to the public internet (`0.0.0.0`) without firewall/authentication.
3. **No Credential Commits**: Never commit `credentials.json`, `.env`, or `GOOGLE_REFRESH_TOKEN` to git.
