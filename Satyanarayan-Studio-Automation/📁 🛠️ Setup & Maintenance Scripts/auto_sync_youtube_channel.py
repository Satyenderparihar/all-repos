#!/usr/bin/env python3
"""
Autonomous YouTube Channel -> GitHub Sync for @dipeshkyd (UCyf1KP1w4XVNKHAGmeEhx1w).
Checks RSS feed, skips existing video IDs, fetches full description/links/chapters,
creates numbered folder + README.md, and updates the master README.md index.
"""
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET

CHANNEL_ID = "UCyf1KP1w4XVNKHAGmeEhx1w"
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GUIDES_DIR = os.path.join(
    REPO_ROOT,
    "📁 📚 Production Standards & Documentation",
    "📁 📺 Video Tutorials & Setup Guides",
)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}


def get_existing_video_ids_and_max_num():
    existing_ids = set()
    max_num = 0
    for entry in os.listdir(GUIDES_DIR):
        m = re.match(r"^📁\s+(\d+)\s+—", entry)
        if m:
            max_num = max(max_num, int(m.group(1)))
        readme = os.path.join(GUIDES_DIR, entry, "README.md")
        if os.path.isfile(readme):
            with open(readme, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
            for vid in re.findall(r"(?:youtu\.be/|youtube\.com/watch\?v=)([a-zA-Z0-9_-]{11})", text):
                existing_ids.add(vid)
    readme_root = os.path.join(GUIDES_DIR, "README.md")
    if os.path.isfile(readme_root):
        with open(readme_root, "r", encoding="utf-8", errors="ignore") as f:
            for vid in re.findall(r"(?:youtu\.be/|youtube\.com/watch\?v=)([a-zA-Z0-9_-]{11})", f.read()):
                existing_ids.add(vid)
    return existing_ids, max_num


def fetch_rss_videos():
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
    req = urllib.request.Request(url, headers=HEADERS)
    xml_data = urllib.request.urlopen(req, timeout=20).read()
    root = ET.fromstring(xml_data)
    ns = {"atom": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    videos = []
    for e in root.findall("atom:entry", ns):
        vid = e.find("yt:videoId", ns).text.strip()
        title = e.find("atom:title", ns).text.strip()
        pub = e.find("atom:published", ns).text[:10]
        videos.append((vid, title, pub))
    # Oldest first so numbering stays chronological
    videos.reverse()
    return videos


def fetch_video_details(vid):
    url = f"https://www.youtube.com/watch?v={vid}"
    req = urllib.request.Request(url, headers=HEADERS)
    html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    m_desc = re.search(r'"shortDescription":"(.*?)","isCrawlable"', html)
    desc = json.loads('"' + m_desc.group(1) + '"') if m_desc else ""
    m_dur = re.search(r'"lengthSeconds":"(\d+)"', html)
    dur_str = ""
    if m_dur:
        secs = int(m_dur.group(1))
        h, rem = divmod(secs, 3600)
        m, s = divmod(rem, 60)
        dur_str = f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
    return desc, dur_str


def main():
    existing_ids, max_num = get_existing_video_ids_and_max_num()
    rss_videos = fetch_rss_videos()
    new_videos = [v for v in rss_videos if v[0] not in existing_ids]

    if not new_videos:
        print("NO_NEW_VIDEOS")
        return

    readme_root = os.path.join(GUIDES_DIR, "README.md")
    added = 0
    for vid, title, pub in new_videos:
        max_num += 1
        desc, dur = fetch_video_details(vid)
        safe_title = title.replace("/", "-").replace("|", "—").strip()
        folder_name = f"📁 {max_num} — {safe_title}"
        folder_path = os.path.join(GUIDES_DIR, folder_name)
        os.makedirs(folder_path, exist_ok=True)

        urls = []
        seen = set()
        for u in re.findall(r'https?://[^\s\)\]>"]+', desc):
            if u not in seen:
                seen.add(u)
                urls.append(u)

        chapters = []
        for line in desc.splitlines():
            cm = re.match(r"^\s*(\d{1,2}:\d{2}(?::\d{2})?)\s*[-–—|]?\s*(.+)$", line.strip())
            if cm:
                chapters.append((cm.group(1), cm.group(2).strip()))

        links_rows = (
            "\n".join(f"| 🔗 **Link {i}** | `{u}` | [Open Link]({u}) |" for i, u in enumerate(urls, 1))
            if urls
            else "| — | No external links in description | — |"
        )
        chap_section = ""
        if chapters:
            chap_rows = "\n".join(f"| **{t}** | {c} |" for t, c in chapters)
            chap_section = f"\n---\n\n## ⏱️ Video Chapters & Timestamps\n\n| Timestamp | Chapter |\n| :--- | :--- |\n{chap_rows}\n"

        dur_label = f" ({dur})" if dur else ""
        md = f"""# {title}

[![Watch {title}](https://img.youtube.com/vi/{vid}/maxresdefault.jpg)](https://youtu.be/{vid})

> 📺 **Exact YouTube Video**: [{title}](https://youtu.be/{vid}){dur_label}  
> 📅 **Published**: {pub}  
> 👤 **Creator**: [@Dipeshkyd](https://www.youtube.com/@dipeshkyd)  
> 🧭 **Step-by-Step Navigation**: [All Videos 🏠](../README.md) | **Video {max_num} (Current)** | [Master Guide 📚](../📝%20DeepX_Google_Flow_Automation_Master_Guide.md)

---

## 🔗 Video {max_num} Resources & Links (From Description)

| # | Resource URL | Direct Link |
| :--- | :--- | :--- |
{links_rows}
{chap_section}
---

## 📝 Complete Video Description (Verbatim)

```text
{desc}
```
"""
        with open(os.path.join(folder_path, "README.md"), "w", encoding="utf-8") as f:
            f.write(md)

        enc_folder = folder_name.replace(" ", "%20").replace("#", "%23")
        with open(readme_root, "a", encoding="utf-8") as f:
            f.write(
                f"\n- [🎬 **Video {max_num} — {title}** *(Published: {pub})*](./{enc_folder}/README.md)\n"
                f"  - [📺 Watch on YouTube{dur_label}](https://youtu.be/{vid})\n"
            )
        added += 1
        print(f"ADDED Video {max_num}: {vid} | {title}")

    print(f"TOTAL_ADDED={added}")


if __name__ == "__main__":
    main()
