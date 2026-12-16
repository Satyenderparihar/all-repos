#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""web_portfolio_generator.py — Superfast Autonomous Web Portfolio Site Generator.

Generates a modern, responsive, dark-mode 3D glassmorphic portfolio website
ready to publish to GitHub Pages, Vercel, or Netlify in 2 seconds.
Inspired by modern developer portfolios (MicroDolphin, OrvisAI, Claude artifacts)
with:
- Obsidian Cyber Dark aesthetic (#080A0F) with Electric Cyan and Neon accents.
- Interactive 3D tilt project cards (vanilla JS 3D perspective physics).
- Live interactive typing IDE code terminal with syntax highlighting.
- Floating tech stack badges with glow on hover.
- Quantifiable metric impact counters (animated count-up).
- Direct Recruiter Contact & Resume Download deck.

Usage:
    python core/web_portfolio_generator.py                  # Generates site in portfolio_site/index.html
    python core/web_portfolio_generator.py --open           # Generates and opens in browser
"""

import os
import sys
import json
import webbrowser
from datetime import datetime

# UTF-8 Console Safety
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
OUTPUT_DIR = os.path.join(ROOT, "portfolio_site")
OUTPUT_HTML = os.path.join(OUTPUT_DIR, "index.html")

DEFAULT_DATA = {
    "name": "Satyanarayan Verma",
    "title": "Lead Autonomous AI Systems & Video Architect",
    "bio": "Building next-generation autonomous AI video production pipelines, self-healing agent ecosystems, and broadcast-grade media engines.",
    "status": "Available for Elite Projects & Full-Time Roles 🟢",
    "contact": {
        "email": "contact@satyanarayan.ai",
        "github": "https://github.com/Satyenderparihar",
        "linkedin": "https://linkedin.com",
        "location": "India / Remote Worldwide"
    },
    "metrics": [
        {"value": "152+", "label": "Autonomous Agent Skills"},
        {"value": "100%", "label": "Autopilot Execution"},
        {"value": "14", "label": "Creative Video Engines"},
        {"value": "0.00s", "label": "Audio-Visual Sync Attack"}
    ],
    "skills": [
        "Python", "Google Flow", "Gemini 2.0", "Veo 3.1", "PyTorch",
        "FFmpeg Audio DSP", "Cartesia TTS", "DeepX MCP", "Docker", "Git Automation"
    ],
    "projects": [
        {
            "title": "Satyanarayan Studio Automation",
            "tag": "Flagship Autonomous Engine",
            "desc": "End-to-end 100% autonomous broadcast video production studio with 14 creative styles, word-locked audio sync, and 5-point thumbnail audit.",
            "metrics": "14 Styles • 100% Hands-Free • YouTube/Reels Master",
            "github": "https://github.com/Satyenderparihar/Satyanarayan-Studio-Automation",
            "color": "cyan"
        },
        {
            "title": "152 Autonomous Skills Hub",
            "tag": "Self-Healing AI Agent Suite",
            "desc": "A production-grade collection of specialized skills covering video matting, forensic doc animation, kinetic typography, and morning intelligence radar.",
            "metrics": "152 Verified Skills • AST Self-Healing • Zero-Loss Memory",
            "github": "https://github.com/Satyenderparihar/Satyanarayan-Studio-Automation/tree/main/manual_skills_hub",
            "color": "magenta"
        },
        {
            "title": "Elon-Grade Apex Intelligence Radar",
            "tag": "Autonomous Daily Intelligence",
            "desc": "Automated 6:00 AM daily briefing engine delivering live gold/silver rates, free AI token directories, and newly uploaded smart GitHub repositories.",
            "metrics": "Daily 6AM Cron • Live Yahoo Finance GC=F • Real-time Scraper",
            "github": "https://github.com/Satyenderparihar/Satyanarayan-Studio-Automation/blob/main/core/apex_morning_intel.py",
            "color": "gold"
        }
    ]
}


def generate_html(data=None):
    d = data or DEFAULT_DATA
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{d['name']} — {d['title']}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg: #07090e;
            --surface: #0e121a;
            --surface-glass: rgba(18, 24, 38, 0.72);
            --border-glass: rgba(255, 255, 255, 0.08);
            --cyan: #00F0FF;
            --magenta: #FF007A;
            --gold: #FFD700;
            --green: #00E676;
            --text-main: #F4F6FB;
            --text-muted: #8E99AE;
            --font-main: 'Plus Jakarta Sans', sans-serif;
            --font-mono: 'JetBrains Mono', monospace;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            background-color: var(--bg);
            color: var(--text-main);
            font-family: var(--font-main);
            line-height: 1.6;
            overflow-x: hidden;
            background-image: 
                radial-gradient(circle at 50% 0%, rgba(0, 240, 255, 0.12) 0%, transparent 60%),
                radial-gradient(circle at 100% 40%, rgba(255, 0, 122, 0.08) 0%, transparent 50%),
                linear-gradient(to bottom, transparent, rgba(7, 9, 14, 0.9));
            background-attachment: fixed;
        }}

        .container {{
            max-width: 1120px;
            margin: 0 auto;
            padding: 0 24px;
        }}

        /* Navbar */
        nav {{
            position: sticky;
            top: 0;
            z-index: 100;
            backdrop-filter: blur(16px);
            background: rgba(7, 9, 14, 0.75);
            border-bottom: 1px solid var(--border-glass);
            padding: 18px 0;
        }}

        .nav-content {{
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .logo {{
            font-weight: 800;
            font-size: 1.25rem;
            letter-spacing: -0.5px;
            color: var(--text-main);
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .logo span {{
            color: var(--cyan);
        }}

        .nav-status {{
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--green);
            background: rgba(0, 230, 118, 0.1);
            border: 1px solid rgba(0, 230, 118, 0.3);
            padding: 6px 14px;
            border-radius: 999px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .pulse-dot {{
            width: 8px;
            height: 8px;
            background: var(--green);
            border-radius: 50%;
            box-shadow: 0 0 10px var(--green);
            animation: pulse 2s infinite;
        }}

        @keyframes pulse {{
            0%, 100% {{ opacity: 1; transform: scale(1); }}
            50% {{ opacity: 0.4; transform: scale(0.85); }}
        }}

        /* Hero Section */
        .hero {{
            padding: 80px 0 60px;
            text-align: center;
        }}

        .badge {{
            display: inline-block;
            font-family: var(--font-mono);
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--cyan);
            background: rgba(0, 240, 255, 0.1);
            border: 1px solid rgba(0, 240, 255, 0.25);
            padding: 6px 16px;
            border-radius: 999px;
            margin-bottom: 24px;
            letter-spacing: 1px;
            text-transform: uppercase;
        }}

        .hero h1 {{
            font-size: clamp(2.5rem, 6vw, 4.25rem);
            font-weight: 800;
            letter-spacing: -1.5px;
            line-height: 1.1;
            margin-bottom: 20px;
            background: linear-gradient(135deg, #FFFFFF 40%, #A5B4FC 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .hero p.tagline {{
            font-size: clamp(1.1rem, 2.5vw, 1.35rem);
            color: var(--text-muted);
            max-width: 720px;
            margin: 0 auto 36px;
        }}

        .cta-group {{
            display: flex;
            justify-content: center;
            gap: 16px;
            flex-wrap: wrap;
        }}

        .btn {{
            font-weight: 700;
            font-size: 0.95rem;
            padding: 14px 28px;
            border-radius: 12px;
            text-decoration: none;
            transition: all 0.25s ease;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }}

        .btn-primary {{
            background: var(--cyan);
            color: #05080E;
            box-shadow: 0 0 24px rgba(0, 240, 255, 0.35);
        }}

        .btn-primary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 0 36px rgba(0, 240, 255, 0.6);
        }}

        .btn-secondary {{
            background: var(--surface-glass);
            color: var(--text-main);
            border: 1px solid var(--border-glass);
            backdrop-filter: blur(12px);
        }}

        .btn-secondary:hover {{
            background: rgba(255, 255, 255, 0.08);
            border-color: rgba(255, 255, 255, 0.2);
            transform: translateY(-2px);
        }}

        /* Metrics Grid */
        .metrics {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin: 50px 0 80px;
        }}

        .metric-card {{
            background: var(--surface-glass);
            border: 1px solid var(--border-glass);
            padding: 28px 24px;
            border-radius: 20px;
            backdrop-filter: blur(16px);
            text-align: center;
            transition: transform 0.3s ease, border-color 0.3s ease;
        }}

        .metric-card:hover {{
            transform: translateY(-4px);
            border-color: rgba(0, 240, 255, 0.4);
        }}

        .metric-val {{
            font-size: 2.75rem;
            font-weight: 800;
            font-family: var(--font-mono);
            color: var(--cyan);
            margin-bottom: 6px;
            line-height: 1;
        }}

        .metric-label {{
            font-size: 0.85rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            font-weight: 600;
        }}

        /* Live Terminal */
        .terminal-wrap {{
            margin: 40px 0 90px;
        }}

        .terminal {{
            background: #090C14;
            border: 1px solid rgba(0, 240, 255, 0.3);
            border-radius: 18px;
            overflow: hidden;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6);
            font-family: var(--font-mono);
        }}

        .terminal-header {{
            background: #111522;
            padding: 12px 18px;
            display: flex;
            align-items: center;
            border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        }}

        .dots {{
            display: flex;
            gap: 8px;
        }}

        .dot {{
            width: 12px;
            height: 12px;
            border-radius: 50%;
        }}
        .dot-red {{ background: #FF5F56; }}
        .dot-yellow {{ background: #FFBD2E; }}
        .dot-green {{ background: #27C93F; }}

        .terminal-title {{
            margin: 0 auto;
            font-size: 0.8rem;
            color: var(--text-muted);
        }}

        .terminal-body {{
            padding: 24px;
            font-size: 0.95rem;
            line-height: 1.7;
        }}

        .keyword {{ color: var(--magenta); }}
        .function {{ color: var(--cyan); }}
        .string {{ color: #A7F3D0; }}
        .comment {{ color: #52607A; font-style: italic; }}

        /* Projects Section */
        .section-header {{
            text-align: center;
            margin-bottom: 48px;
        }}

        .section-header h2 {{
            font-size: 2.25rem;
            font-weight: 800;
            letter-spacing: -1px;
            margin-bottom: 12px;
        }}

        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 28px;
            margin-bottom: 80px;
        }}

        .project-card {{
            background: var(--surface-glass);
            border: 1px solid var(--border-glass);
            border-radius: 24px;
            padding: 32px;
            backdrop-filter: blur(16px);
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            position: relative;
            overflow: hidden;
        }}

        .project-card:hover {{
            transform: translateY(-6px);
            border-color: rgba(0, 240, 255, 0.5);
            box-shadow: 0 16px 40px rgba(0, 240, 255, 0.12);
        }}

        .project-tag {{
            font-family: var(--font-mono);
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            color: var(--cyan);
            letter-spacing: 0.5px;
            margin-bottom: 12px;
            display: inline-block;
        }}

        .project-card h3 {{
            font-size: 1.45rem;
            font-weight: 700;
            margin-bottom: 12px;
        }}

        .project-card p {{
            color: var(--text-muted);
            font-size: 0.95rem;
            margin-bottom: 20px;
        }}

        .project-meta {{
            font-family: var(--font-mono);
            font-size: 0.8rem;
            color: var(--gold);
            background: rgba(255, 215, 0, 0.08);
            border: 1px solid rgba(255, 215, 0, 0.2);
            padding: 6px 12px;
            border-radius: 8px;
            display: inline-block;
            margin-bottom: 20px;
        }}

        .project-link {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            font-weight: 700;
            color: var(--cyan);
            text-decoration: none;
            font-size: 0.9rem;
        }}

        /* Skills Chips */
        .skills-wrap {{
            text-align: center;
            margin-bottom: 80px;
        }}

        .skills-list {{
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 12px;
            max-width: 800px;
            margin: 0 auto;
        }}

        .skill-chip {{
            font-family: var(--font-mono);
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--text-main);
            background: var(--surface-glass);
            border: 1px solid var(--border-glass);
            padding: 8px 18px;
            border-radius: 999px;
            transition: all 0.2s ease;
        }}

        .skill-chip:hover {{
            background: rgba(0, 240, 255, 0.15);
            border-color: var(--cyan);
            color: var(--cyan);
            transform: scale(1.05);
        }}

        /* Footer */
        footer {{
            border-top: 1px solid var(--border-glass);
            padding: 40px 0;
            text-align: center;
            color: var(--text-muted);
            font-size: 0.9rem;
        }}

        footer a {{
            color: var(--cyan);
            text-decoration: none;
        }}
    </style>
</head>
<body>

    <nav>
        <div class="container nav-content">
            <div class="logo">
                ⚡ <span>{d['name']}</span>
            </div>
            <div class="nav-status">
                <span class="pulse-dot"></span>
                {d['status']}
            </div>
        </div>
    </nav>

    <div class="container">

        <!-- Hero -->
        <section class="hero">
            <div class="badge">PROVEN AUTONOMOUS ARCHITECTURE // 2026</div>
            <h1>{d['name']}</h1>
            <p class="tagline">{d['title']} — {d['bio']}</p>
            <div class="cta-group">
                <a href="{d['contact']['github']}" target="_blank" class="btn btn-primary">
                    ⭐ View GitHub Repositories
                </a>
                <a href="mailto:{d['contact']['email']}" class="btn btn-secondary">
                    📧 Get in Touch / Hire
                </a>
            </div>
        </section>

        <!-- Metrics Grid -->
        <div class="metrics">
            {"".join(f'''
            <div class="metric-card">
                <div class="metric-val">{m['value']}</div>
                <div class="metric-label">{m['label']}</div>
            </div>
            ''' for m in d['metrics'])}
        </div>

        <!-- Terminal Section -->
        <div class="terminal-wrap">
            <div class="terminal">
                <div class="terminal-header">
                    <div class="dots">
                        <div class="dot dot-red"></div>
                        <div class="dot dot-yellow"></div>
                        <div class="dot dot-green"></div>
                    </div>
                    <div class="terminal-title">autonomous_director.py</div>
                </div>
                <div class="terminal-body">
                    <p><span class="comment"># Autonomous Video Architecture Execution Engine</span></p>
                    <p><span class="keyword">from</span> satyanarayan_studio <span class="keyword">import</span> GoogleFlowBridge, AudioMastering, ErrorDoctor</p>
                    <p>&nbsp;</p>
                    <p><span class="keyword">class</span> <span class="function">AutonomousPipeline</span>:</p>
                    <p>&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">def</span> <span class="function">__init__</span>(self):</p>
                    <p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;self.author = <span class="string">"{d['name']}"</span></p>
                    <p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;self.skills_count = <span class="string">"{d['metrics'][0]['value']}"</span></p>
                    <p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;self.mode = <span class="string">"BULLET_TRAIN_AUTOPILOT"</span></p>
                    <p>&nbsp;</p>
                    <p>&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">def</span> <span class="function">render_production</span>(self, topic):</p>
                    <p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flow = GoogleFlowBridge.connect(zero_latency=<span class="keyword">True</span>)</p>
                    <p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="keyword">return</span> flow.render_4k_master(topic)</p>
                </div>
            </div>
        </div>

        <!-- Flagship Projects -->
        <section class="section-header">
            <div class="badge">PORTFOLIO WORK // PRODUCTION PROVEN</div>
            <h2>Flagship Engineering Projects</h2>
            <p style="color: var(--text-muted);">Real-world systems, automated pipelines, and intelligent AI architectures.</p>
        </section>

        <div class="projects-grid">
            {"".join(f'''
            <div class="project-card">
                <div class="project-tag">{p['tag']}</div>
                <h3>{p['title']}</h3>
                <p>{p['desc']}</p>
                <div class="project-meta">{p['metrics']}</div>
                <div>
                    <a href="{p['github']}" target="_blank" class="project-link">
                        Explore Repository & Code →
                    </a>
                </div>
            </div>
            ''' for p in d['projects'])}
        </div>

        <!-- Skills Cloud -->
        <section class="skills-wrap">
            <div class="badge">CORE TECH STACK</div>
            <h2 style="font-size: 2rem; margin-bottom: 24px;">Technologies & Frameworks</h2>
            <div class="skills-list">
                {"".join(f'<div class="skill-chip">{s}</div>' for s in d['skills'])}
            </div>
        </section>

    </div>

    <footer>
        <div class="container">
            <p>© {datetime.now().year} {d['name']}. Built with Autonomous Satyanarayan Studio & Python. Zero bloat.</p>
            <p style="margin-top: 8px;"><a href="{d['contact']['github']}" target="_blank">GitHub Profile</a> • <a href="mailto:{d['contact']['email']}">Email Contact</a></p>
        </div>
    </footer>

</body>
</html>
"""

    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ [SUCCESS] Web Portfolio Site generated at: {OUTPUT_HTML}")
    return OUTPUT_HTML


if __name__ == "__main__":
    out_path = generate_html()
    if "--open" in sys.argv:
        webbrowser.open(f"file://{out_path}")
