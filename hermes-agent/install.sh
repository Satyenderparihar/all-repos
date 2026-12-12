#!/bin/bash
set -e
echo "🚀 Setting up Hermes Agent environment..."
if ! command -v python3 &> /dev/null; then
    if command -v pkg &> /dev/null; then
        pkg install -y python git
    elif command -v brew &> /dev/null; then
        brew install python git
    elif command -v apt &> /dev/null; then
        sudo apt update && sudo apt install -y python3 python3-pip git
    fi
fi
echo "✅ Hermes Agent setup complete!"
echo "Run 'python3 scripts/hermes_runner.py' to launch."
