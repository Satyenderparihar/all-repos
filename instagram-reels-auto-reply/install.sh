#!/usr/bin/env bash
set -e
echo "Installing Instagram Auto-Reply Bot dependencies..."
chmod +x instagram_auto_reply.py
python3 instagram_auto_reply.py --test
echo "Installation complete!"
