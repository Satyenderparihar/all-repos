#!/usr/bin/env python3
"""Master CLI Engine for YouTube Agent Skill Suite (11 Skills, 6 Python Tools)."""
import os, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ["-h", "--help"]:
        print("""
🎬 YouTube Agent Skill Suite (11 Skills & 6 Python Tools)
Commands:
  python engine.py hookscore --hook "..."        # 5-property hook scorer (21 formulas)
  python engine.py title --title "..." --thumb "..." # Title + Thumbnail linter
  python engine.py deadair transcript.srt        # Cut dead air & fillers
  python engine.py retention retention.csv       # Pinpoint retention leaks & cliffs
  python engine.py chapters transcript.srt       # Validated YouTube chapters
  python engine.py swipe collected.json          # Niche outlier video analyzer
""")
        sys.exit(0)
    cmd = sys.argv[1]
    args = sys.argv[2:]
    PARENT = os.path.dirname(HERE)
    tool_map = {
        "hookscore": os.path.join(PARENT, "yt-script", "hookscore.py"),
        "title": os.path.join(PARENT, "yt-package", "title.py"),
        "deadair": os.path.join(PARENT, "yt-edit", "deadair.py"),
        "retention": os.path.join(PARENT, "yt-retention", "retention.py"),
        "chapters": os.path.join(PARENT, "yt-chapters", "chapters.py"),
        "swipe": os.path.join(PARENT, "yt-viral", "swipe.py"),
    }
    if cmd in tool_map:
        target = tool_map[cmd]
        subprocess.run([sys.executable, target] + args)
    else:
        print(f"Unknown command '{cmd}'. Run with --help for options.")

if __name__ == "__main__":
    main()
