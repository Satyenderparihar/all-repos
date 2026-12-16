#!/data/data/com.termux/files/usr/bin/bash
# install.sh -- 1-Click Installer for Repli & Instagram Auto Comment-to-DM Engine
# Compatible with Termux (Android), Linux, and macOS

echo "=========================================================="
echo "🚀 Installing Instagram Auto Comment-to-DM Engine..."
echo "=========================================================="

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
chmod +x "$DIR/instagram_auto_reply.py"

echo "✓ Permissions configured successfully."
echo "✓ Testing simulation engine..."
python3 "$DIR/instagram_auto_reply.py" --test

echo "=========================================================="
echo "✅ Installation complete! You can run:"
echo "   python3 $DIR/instagram_auto_reply.py --test"
echo "   python3 $DIR/instagram_auto_reply.py --info"
echo "=========================================================="
