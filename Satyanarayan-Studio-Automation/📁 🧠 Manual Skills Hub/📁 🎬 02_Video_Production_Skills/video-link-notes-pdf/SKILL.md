---
name: video-link-notes-pdf
description: 4K Video Link to Clean Frame-by-Frame PDF Notes Engine. Whenever the user sends a video link (YouTube, Shorts, Reels, TikTok, Drive/MP4) asking for PDF notes, 4K frames, everything added in the video, prompts, description, tags, script, comments, or redirect/social links, run video_link_notes_pdf.py immediately and deliver ONE crisp 4K PDF + complete breakdown in chat.
version: 3.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
---

# 4K Video Link to Clean PDF Notes Engine

> Whenever the user sends any video link, extract **highest video quality up to 4K**, extract **4K UHD (`3840px`) crisp full-width frames**, capture **everything added & configured in the video**, and deliver **ONE clean PDF** directly in `/sdcard/Download/Satyanarayan_Video_Notes/<Title>_<id>.pdf`.

## CLI Usage

```bash
# Default: 4K UHD full-width frame cards (24 frames) + complete breakdown
python3 studio.py notes "<VIDEO_URL>" --json

# Also keep raw 4K JPEG frames folder on storage
python3 studio.py notes "<VIDEO_URL>" --save-assets --json

# Pass visually inspected on-screen prompts & added items JSON
python3 studio.py notes "<VIDEO_URL>" --prompts-json prompts.json --details-json details.json --artifact-dir "<ARTIFACT_DIR>" --json
```
