# 9:16 Vertical Safe Zones Reference (1080 × 1920)

When producing 9:16 vertical videos for Instagram Reels, YouTube Shorts, and TikTok, key visual content (heads, text, stamps, stickers, callouts) must stay strictly within the universal safe zone to prevent UI clipping by app overlays.

## 📱 Universal Safe Area Geometry (1080 × 1920)

| Region | Boundary (px) | Normalized (0.0 - 1.0) | Reason / App UI Element |
|---|---|---|---|
| **Top Margin** | `0px - 180px` | `y: 0.00 - 0.094` | Phone status bar, camera hole-punch, Instagram header, search bar |
| **Bottom Margin** | `1560px - 1920px` (360px) | `y: 0.812 - 1.00` | Account handle, caption marquee, audio title, comment box |
| **Right Rail** | `930px - 1080px` (150px) | `x: 0.861 - 1.00` | Like, Comment, Share, Remix, Bookmark vertical action buttons |
| **Left Rail** | `0px - 60px` | `x: 0.00 - 0.055` | Screen edge padding for borderless displays |

---

## 🎯 Active Content Canvas (Safe Core Zone)
- **Width**: `60px` to `930px` (Effective usable width: `870px`)
- **Height**: `180px` to `1560px` (Effective usable height: `1380px`)
- **Center Focal Point**: `x = 495px`, `y = 870px` (Normalized: `(0.46, 0.45)`)

---

## 🔡 Dynamic Caption Band
- Place active kinetic word-by-word captions at:
  - `y = 1350px - 1500px` (Normalized: `y: 0.70 - 0.78`)
  - Font Size: `54px - 64px` in bold sans-serif (`Montserrat-Bold`, `Baloo2-ExtraBold`, `NotoSansDevanagari-VF@700`)
  - Single line preferred (max 2 lines).
  - High-contrast background pill or glowing drop shadow.
