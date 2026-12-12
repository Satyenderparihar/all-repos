#!/usr/bin/env bash
set -euo pipefail

echo "=========================================================="
echo "📱 Installing Antiglaude Bridge (Android Termux / AntiGem)"
echo "🛡️  RAM Safe Mode: ~60-120 MB RAM | Zero Heavy Models"
echo "=========================================================="

python3 -m pip install --no-cache-dir --upgrade pip || true
python3 -m pip install --no-cache-dir -e .

echo ""
echo "✅ Mobile installation complete!"
echo "📌 Note: Android does not have desktop Antigravity IDE state.vscdb."
echo "   Set GOOGLE_REFRESH_TOKEN + credentials.json before starting:"
echo "   export GOOGLE_REFRESH_TOKEN='your_burner_refresh_token'"
echo "👉 Start Gateway: bash "📁 📱 Mobile/start_mobile.sh""
