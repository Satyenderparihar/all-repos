---
name: YouTube Autopilot
description: Extract YouTube video intelligence & comments, store SEO/chapter packs, and automate YouTube Studio uploads via AntiGem WebView.
---

# YouTube & Shorts Autopilot

## Workflow

1. Save title, description, tags, chapters, and media paths in `yt_seo_pack` (`action: "save"`).
2. Use `yt_extract_video_intel` on competitor/trending YouTube watch or Shorts pages to mine hooks, tags, and audience comments.
3. Call `yt_studio_status` (`open_if_missing: true`) to verify `studio.youtube.com` is logged in (use mobile view mode during Google sign-in).
4. Run `yt_studio_upload_video` to upload `.mp4` + thumbnail and fill title/description, then review before publishing.
5. Use `yt_studio_post_comment` (`confirm_post: false` to preview, `true` to post) for pinned debate hooks.
