# STYLES.md — Locked Roblox 3D Viral Storytelling Bible (v2.3.0)

## 1. Master Style Lock (Pre-Locked — Never Ask User)
Every generated image and video prompt MUST append this exact style lock:
`3D blocky Roblox R6-style toy-block character animation, smooth glossy plastic surfaces, bright clean daylight Roblox Studio lighting, expressive 2D cartoon face decal, vibrant saturated colors, [ASPECT_RATIO] framing, clean composition, zero text, no subtitles, no watermarks`

## 2. Lighting Arcs by Story Act
- **Act 1 (Setup / World Rule):** Bright clean Roblox Studio daylight, crisp skybox, vivid greens/blues, zero muddy shadows.
- **Act 2 (Trap / Escalation / 2:00 AM Twist):** High-contrast deep indigo night lighting OR dramatic museum/office spotlight beam with rim light.
- **Act 3 (Reversal / Poetic Justice):** Warm golden sunrise OR bright comedic studio lighting.

## 3. Exaggerated 2D Face Decal Library (Swap Every 2–3 Seconds)
- `Calm / Default` (`smile` / `blank`): Simple dot eyes, small curved smile.
- `Wide-Mouthed Panic` (`scared` / `nervous`): Giant open mouth, wide eyes, sweat drop.
- `Smug / Villain Grin` (`smirk` / `evil`): Half-lidded eyes, raised eyebrow, mischievous smirk.
- `Shocked / Brain-Melt` (`shock` / `dizzy`): Oversized white circular eyes with tiny dots or spirals, open O-mouth.

*(Note: In `story.json`, always use exact valid keys from `engine/js/faces.js` — `studio_engine.py validate` blocks any invalid expression.)*

## 4. 2D Motion-Graphic Cut-In Cards (Zero-Text AI Workaround)
Because AI video models distort text, NEVER put prices, CVs, contracts, bank balances, or signs inside AI video prompts. Instead, cut to a crisp 1.0–1.5 second 2D graphic card in post-production (or animated `.ass` subtitles in `assemble-flow`):
- **Background:** Vibrant purple starry gradient (Kuku EDITZ style) OR bold comic halftone burst.
- **Typography:** Giant bold uppercase sans-serif, high contrast (white/gold on dark purple), 3D extrusion shadow, spring-pop bounce + whoosh/ding SFX.

## 5. Google Flow Scene-Split Law (Strictly 4s–6s Clips, NEVER 15s Monoliths)
- **NEVER generate a single 10s–15s monolithic clip in Google Flow.** Long single-prompt generations drift, lose energy, and look slow/unprofessional.
- **ALWAYS split every video into tight `4s`, `5s`, or `6s` Google Flow scenes** (`SHOTS.json`, enforced via `python3 scripts/studio_engine.py lines-to-shots` & `validate`). For `Veo 3.1 - Lite`, snap strictly to `4s` or `6s`.
- Each clip focuses on **1 clear action + concrete lens/angle/lighting** (`24mm low-angle push-in`, `35mm whip tracking`, `85mm tight reaction close-up`, `24mm high crane sweep`), then post-editing cuts every **1.5–2.5 seconds** across angles and motion-graphic overlays.

## 6. Extraordinary Audience-Engaging Motion Graphics & Animation System
Rotate engaging motion-graphic elements across scenes (never repeat the same design in consecutive shots):
- **Mind Hook (`fx.mind` / `mind_burst`):** Pulsing glowing brain icon, shockwave rings, electric lightning arcs, rotating dashed halo, glossy pill sub-badge (`WAIT WHAT?!`).
- **Rule Reveal Card (`fx.rule` / `rule_card`):** Dark frosted glass `"TOWN RULE"` card with spring badge & animated underline sweep.
- **Brain Test / Interactive Poll (`fx.poll` / `fx.callout` / `brain_test_poll`):** Audience challenge card (`TEST YOUR BRAIN`) with live vote-share bar animation (`78% vs 22%`).
- **Bento Stat Count-Up (`fx.stat` / `stat_counter`):** Animated `0 -> target` counter with diagonal glass sheen sweep, target-hit star glint & color shift.
- **Alert / Breaking Ticker (`fx.ticker` / `fx.alert` / `red_alert_ticker`):** High-urgency hazard banner with scrolling diagonal stripes & pulsing red live beacon.
- **Countdown Ring (`fx.countdown` / `countdown_ring`):** Radial ticking timer ring (`3 -> 2 -> 1`) with per-second circular shockwave ripple.
- **Kinetic Word Slam (`fx.kinetic` / `kinetic_word_slam`):** Full-screen starry-purple or comic sunburst cut-in card with 3D extruded staggered word pops.
- **Split Comparison (`fx.vs` / `vs_compare`):** Animated dual-tone `BEFORE vs AFTER` / `NORMAL vs CHAOS` badge with center `VS` emblem.
- **Push Notification (`fx.notif` / `phone_notif`):** Sliding glass iOS/Roblox notification banner (`TOWN ALERT`).
- **Pointer Arrow & Reticle (`fx.arrow` / `spotlight_arrow`):** Scale-safe animated dashed curve + dual crosshair rings tracking a 3D actor.
- **Speed Lines (`fx.speedlines`) & Chromatic Shockwave (`fx.shockwave`):** Anime action perimeter lines & RGB shockwave ripples on high-energy twists.
- **Captions & Retention Bar:** `style.progress: true` + `style.caption.design: "glow" | "kinetic" | "pop3d" | "pill" | "box"` (100% Unicode-safe for Hindi, Nepali, Hinglish, English).

## 7. DeepX Google Flow Reference Locking & Model Standard
- **Login & Mode Gate:** Call `deepx_check_login` first; ask `generation_mode` (`"agent"` vs `"standard"`) ONCE before dispatching `deepx_generate`.
- **Compulsory `@handle` Reference Lock:** Generate/upload character portraits first (`Nano Banana 2.1` via `deepx_auto_character_pipeline` with valid `video_model`: `"veo-omni" | "veo-lite" | "veo-quality"`), wait 100% completion, and mention `@hero` / `@rival` directly in every `SHOTS.json` prompt.
- **Single-Call Dispatch:** Pass all scene prompts in one `deepx_generate` call (`prompts: [...]`, `Omni Flash 1.2` default or `Veo 3.1 - Lite`, `quality` AND `resolution` set, `max_per_part: 24`, `autopilot: true`, `auto_fallback: true`, `download: true`), poll with `deepx_job_status` (`wait_seconds: 30`).
- **Bulk Sharding, Stitch & Verify:** Export payloads via `python3 scripts/studio_engine.py deepx-pack <project>`, assemble downloaded clips + animated captions + `-14 LUFS` sound via `assemble-flow`, and verify via `python3 scripts/studio_engine.py verify <project>`.
