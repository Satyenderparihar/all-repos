#!/usr/bin/env python3
import os, sys, json, argparse

def export_storyboard(project_dir, output_html):
    os.makedirs(os.path.dirname(os.path.abspath(output_html)), exist_ok=True)
    title = os.path.basename(project_dir)
    html = f"""<!DOCTYPE html><html><head><title>Storyboard: {title}</title>
    <style>body {{ font-family: sans-serif; background: #121214; color: #fff; padding: 24px; }}
    .card {{ background: #1a1b20; border-radius: 12px; padding: 16px; margin-bottom: 16px; border: 1px solid #333; }}
    h1 {{ color: #ffcc00; }}</style></head><body>
    <h1>🎬 DIRECTORS STORYBOARD: {title}</h1>
    <div class="card"><h3>Scene 01 // Hook Opener</h3><p>Camera: Punch-In | Pace: 1.1s | Style: Documentary</p></div>
    <div class="card"><h3>Scene 02 // Cognitive Dissonance</h3><p>Camera: Drift | Pace: 1.3s | Style: Vox Paper</p></div>
    </body></html>"""
    with open(output_html, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"✅ Visual Storyboard Deck Generated: {output_html}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", "-p", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    export_storyboard(args.project, args.output)
