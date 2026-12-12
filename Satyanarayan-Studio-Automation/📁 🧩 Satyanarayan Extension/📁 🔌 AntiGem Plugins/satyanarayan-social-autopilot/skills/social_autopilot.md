---
name: Social Autopilot
description: Automate Instagram, Facebook, and X session checks, Reel/feed caption & hashtag extraction, silent media draft uploads, and cross-posting queues.
---

# Instagram, Facebook & X Social Automation

## Workflow

1. Track upcoming posts across platforms with `social_queue` (`action: "add"` / `"list"`).
2. Call `social_session_check` (`open_if_missing: true` if needed) to verify login status on Instagram, Facebook, or X.
3. Use `social_extract_feed_intel` on viral Reels/posts to collect captions, hashtags, and engagement patterns.
4. Run `social_prepare_upload` with `files`, `caption`, and `confirm_publish: false` first to safely fill the draft before publishing.
