# 📱 Android Mobile / Termux Guide — Antiglaude Bridge

## Hardware & RAM Safety
- **Disk Footprint**: ~266 KB source + ~45 MB pure-Python/wheel dependencies (`fastapi`, `uvicorn`, `httpx`, `pydantic`, `rich`, `typer`).
- **RAM Usage**: ~60–120 MB active memory (100% safe for Android phones — well below 1.5 GB RAM limit, zero local model weights downloaded).

## Important Android Difference
On Windows/macOS, Antiglaude automatically extracts the OAuth refresh token from desktop **Antigravity IDE** (`state.vscdb` or Windows Credential Manager).
On **Android Termux**, desktop Antigravity IDE is not installed locally, so you have two ways to run:

### Option 1: Direct Termux Execution (with Burner Refresh Token)
1. Copy `credentials.example.json` to `credentials.json` (or set `GOOGLE_OAUTH_CLIENT_ID` & `GOOGLE_OAUTH_CLIENT_SECRET`).
2. Export your refresh token in `.env`:
   ```bash
   export GOOGLE_REFRESH_TOKEN="1//0g..."
   ```
3. Run:
   ```bash
   bash "📁 📱 Mobile/start_mobile.sh"
   ```
4. In another Termux session, run Claude Code CLI:
   ```bash
   export ANTHROPIC_BASE_URL="http://127.0.0.1:8080"
   export ANTHROPIC_API_KEY="test"
   export CLAUDE_CODE_AUTO_MODE_SERVER="0"
   claude
   ```

### Option 2: Run Bridge on PC & Connect from Mobile
Run Antiglaude on your PC (`127.0.0.1:8080`) or over Tailscale/SSH port-forward (`ssh -L 8080:127.0.0.1:8080 user@pc`) so your PC's Antigravity IDE OAuth session handles token renewal seamlessly.
