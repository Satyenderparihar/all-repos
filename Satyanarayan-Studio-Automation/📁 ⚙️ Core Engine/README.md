# ⚙️ Satyanarayan Studio // Core Rendering & Processing Engine

> 🚀 **The Procedural Python & OpenCV Engine**: High-performance, lightweight rendering core providing mathematical wave synthesis, font rendering, chroma-keying, audio ducking, and video assembly with zero heavy external GUI dependencies.

---

## 🗂️ Core Architecture Modules

| Module | Purpose |
| :--- | :--- |
| **[`studio.py`](../studio.py)** | Master unified CLI entry point orchestrating all studio commands (`voice`, `plan`, `prompts`, `generate`, `key`, `check`, `sheet`, `mix`, `render`, `ocr`, `selftest`). |
| **`img_to_text.py`** | Superfast multi-core offline batch Image-to-Text (OCR) engine (`--fast` / `--accurate`, dark-banner auto-fix, TSV card parser, checkpoint resume for 100,000+ images). |
| **`engine/`** | The modular v2 rendering engine: `layouts.py` (slot coordinates & collision checks), `renderer.py` (scene drawing), `variety.py` (creative motif budget), and `items.py` (stamps, kickers, counters, callouts). |
| **[`strict_sync.py`](strict_sync.py)** | 0.000s audio-visual attack synchronizer; trims digital dead air to lock Audio Sample 0 directly to Video Frame 0. |
| **[`key.py`](key.py)** | Magenta (`#FF00FF`) chroma-keying with lossless alpha edge recovery, adaptive die-cut white contour outlines, and padded soft shadows. |
| **[`mix.py`](mix.py)** | Broadcast audio engine mastering to YouTube's -14 LUFS standard with automatic voice ducking (-18dB) and SFX placement. |
| **[`cartesia_tts.py`](cartesia_tts.py)** | Cartesia AI neural TTS speech synthesis with exact word-level millisecond timestamp extraction. |
| **[`flow_bridge.py`](flow_bridge.py)** | DeepX WebSocket / gRPC communication bridge connecting to Google Flow. |
| **[`selftest.py`](selftest.py)** | Comprehensive system verification suite testing environments, layouts, frame caches, and style engines on the current machine. |
| **[`trends.py`](trends.py)** | Real-time multi-platform trend scanner for viral YouTube documentary topics. |

