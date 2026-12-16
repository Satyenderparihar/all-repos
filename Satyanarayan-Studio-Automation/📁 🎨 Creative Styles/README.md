# 🎨 Satyanarayan Studio // Creative Style Engines

> 🎬 **15 Production-Grade Visual Style Packs**: Dynamic visual rendering styles configured via the `"style"` field in `EDIT.json`. Every engine provides dedicated color palettes, font pairings, layout slots, and procedural animation recipes.

---

## 🎭 The 15 Creative Style Engines

| Style Engine | Aliases | Visual Aesthetic & Theme | Included Recipes |
| :--- | :--- | :--- | :--- |
| **[`vox_documentary.py`](vox_documentary.py)** | `documentary`, `paper`, `vox`, `collage` | **Vox Paper Collage**: Waxy paper textures, code-drawn analog clock sweeps, tactical maps with shockwaves, and forensic red strings. | `numeral_collage`, `strip_card`, `desk_collage`, `pen_loops`, `bar_chart`, `framed_portrait`, `wide_blocks` |
| **[`stickman_hybrid.py`](stickman_hybrid.py)** | `sticker`, `doodle`, `stickman`, `whiteboard` | **Modern Stickman Explainer**: Warm `#F8F6EF` fine paper canvas, bold black ink stickman poses, 3-color accents (yellow/blue/red), and die-cut cutout stickers. | `row3_labels`, `row2_labels`, `retro_hero`, `flatlay_desk`, `pop_title` |
| **[`suspense_crime.py`](suspense_crime.py)** | `noir`, `crime`, `suspense`, `truecrime` | **True-Crime Noir Thriller**: Dark chiaroscuro shadows, police height charts, evidence cork boards with red strings, and distressed rubber stamps. | `cold_open`, `evidence_board`, `prime_suspect`, `witness_quote` |
| **[`dark_psychology.py`](dark_psychology.py)** | `psychology`, `stoic`, `mind`, `manipulation` | **Dark Psychology & Stoic Mind**: Classical Greco-Roman marble sculptures, obsidian voids, cognitive paradox traps, and antique gold revelation accents. | `stoic_revelation`, `mind_trap`, `cognitive_chess` |
| **[`scam_investigation.py`](scam_investigation.py)** | `scam`, `coffeezilla`, `crypto_scam`, `fraud` | **Coffeezilla & Cyber Scam Expose**: Leaked encrypted chat bubbles, red transaction drains, fake guru callouts, and cybernetic dark grids. | `rugpull_alert`, `fake_guru_expose`, `wire_transfer_heist` |
| **[`financial_heist.py`](financial_heist.py)** | `cash_burn`, `financial`, `heist` | **Wall Street Financial Thriller**: Giant live ticking cash-burn counters, plunging red candlestick crashes, and SWIFT wire cascades. | `live_cash_burn`, `candlestick_crash`, `swift_wire_heist` |
| **[`geopolitical_map.py`](geopolitical_map.py)** | `geopolitical`, `borders`, `chokepoint`, `map` | **Johnny Harris Geopolitical Map**: High-res satellite terrain flyovers, glowing shipping corridor traces, and military briefing HUDs. | `chokepoint_corridor`, `border_dispute`, `tactical_briefing` |
| **[`kurzgesagt_science.py`](kurzgesagt_science.py)** | `kurzgesagt`, `science`, `cosmic`, `space` | **Kurzgesagt Flat Vibrant Science**: Deep cosmic nebulae, glowing planetary orbits, cellular biology models, and exponential scale multipliers. | `scale_hero`, `comparison_duo`, `orbit_focus` |
| **[`magnates_wealth.py`](magnates_wealth.py)** | `magnates`, `wealth`, `money`, `empire` | **Magnates Media Wealth & Empire**: Wet Manhattan night penthouses, massive steel bank vaults, 24K gold bullion, and luxury Swiss chronographs. | `titan_spotlight`, `market_crash`, `ledger_dossier` |
| **[`kinetic_typography.py`](kinetic_typography.py)** | `kinetic`, `typography`, `motion_type` | **Kinetic Typography**: Large-scale dynamic type compositions, word stacks, animated counter heroes, and bold high-contrast manifestos. | `mega_word`, `word_stack`, `counter_hero`, `manifesto`, `split` |
| **[`portfolio_showcase.py`](portfolio_showcase.py)** | `portfolio`, `dev_portfolio`, `resume` | **3D Glassmorphic Developer Reel**: Live IDE code terminal typing, floating tech stack badges, and kinetic count-up metrics for vertical Reels. | `portfolio` |
| **[`cute_toon.py`](cute_toon.py)** | `toon`, `cartoon`, `character`, `cute` | **2D Character Storytelling (v3 Character Mode)**: Cute 2D host presenter walking, talking, lip-syncing to Cartesia audio, and reacting across parallax stages. | `presenter_explain`, `stage_walk`, `react_reveal` |
| **[`box.py`](box.py)** | `box`, `card`, `editorial`, `premium` | **Premium Editorial Box**: Modern Bento-box grids, KPI metric cards, side-by-side comparison tables, and numbered lists. | `stat_moment`, `kpi_row`, `compare_card`, `numbered_list` |
| **[`arcade.py`](arcade.py)** | `arcade`, `8bit`, `pixel`, `retro` | **8-Bit Retro Arcade**: Nostalgic pixel-art badges, arcade HP bars, coin counters, and CRT scanline overlays. | `arcade_intro`, `boss_battle`, `pixel_dialogue` |
| **[`cinematic.py`](cinematic.py)** | `cinematic` | **Cinematic Letterbox**: 2.39:1 CinemaScope widescreen bars, anamorphic cyan flares, and subtle camera drift moves. | `cinematic_widescreen`, `anamorphic_reveal` |

---

## 🛠️ How to Use a Style in Your Video

In your project's `EDIT.json`, simply set the `"style"` field to any style name or alias:
```json
{
  "style": "vox_documentary",
  "fps": 30,
  "scenes": [...]
}
```

To list all available styles and preview recipes from the CLI:
```bash
python studio.py styles
python studio.py recipes <style_name>
```

