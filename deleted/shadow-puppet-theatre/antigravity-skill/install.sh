#!/usr/bin/env bash
set -e
echo "🎬 Installing Shadow Puppet Theatre (antigravity-skill)..."
python3 build.py vertical
python3 build.py player

if [ -n "$TERMUX_VERSION" ] || [ -d "/data/data/com.termux" ] || [ -d "/data/user/0/ai.antigem" ]; then
  echo "📱 Mobile/Termux detected!"
  echo "👉 Local MP4 render ke liye 'chromium' (~800MB-1GB) lagta hai."
  echo "👉 Best & Fast: GitHub Actions (.github/workflows/render-shadow-puppet.yml) se Cloud par MP4 banayein."
else
  echo "💻 PC/Linux/macOS detected! Installing puppeteer-core..."
  npm install --no-save puppeteer-core || true
  echo "✅ Ready! Run: node render.mjs render (16:9) OR VERTICAL=1 node render.mjs render (9:16)"
fi
