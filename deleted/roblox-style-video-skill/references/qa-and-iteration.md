# Quality checks, iteration and troubleshooting

## Look before you render (preview sheets)
`node scripts/render.mjs preview <project>` renders 3 frames per shot (start/middle/end) at half resolution into `build/preview/sheet.jpg` in seconds. **Open it with the Read tool and actually look.** Red bars mark cuts. For a specific moment: `--times 4.2,4.4,4.6`. For an even sweep: `--every 0.5`.

Check every shot for:
- [ ] Subject framed: face visible and not cut off at the top, not hidden behind furniture, a podium or another actor
- [ ] Caption readable and not covering the face (captions sit at 72.5% height; move the subject up with `"look": [0,-0.5,0]`, or shift the caption with `style.caption.y`)
- [ ] Faces show the intended expression at the key line
- [ ] Night looks like night; day flips back where intended
- [ ] Signs/stamps don't cover the subject's face (sign = top quarter)
- [ ] Every shot has movement (default `push`); some shots should be bigger moves (whip, crane, track, crash)
- [ ] Shot sizes vary: wide → medium → close rhythm, not five mediums in a row
- [ ] Nothing pokes through anything (actors inside desks, the camera inside a crowd)
- [ ] `render.mjs check` shows **no warnings**

## After the full render (Compulsory Zero-Mistake QA Gate)
1. Run `python3 scripts/studio_engine.py verify <project>` — automatically runs `ffprobe` (video/audio codecs, resolution, FPS, duration parity), verifies audio energy at `0.0–1.0s` and the final `1.2s`, measures `-14 LUFS` integrated loudness & `< -1.0 dBTP` true peak, and saves a 6-frame verification strip to `build/verify_frames.jpg`.
2. Open `build/verify_frames.jpg` with the Read tool and visually confirm clean framing, crisp captions, and zero artifacts.
3. Only then tell the user it's done (and embed the verified MP4 cleanly in chat).

## Turning feedback into fixes
Users rarely speak in engine terms. Ask for the **time stamp or shot number** when the feedback is vague ("which moment?"), then map it:

| user says | change |
|---|---|
| "too zoomed in", "can't see him" | camera `shot` one size wider, or `from` another side |
| "boring", "too static" | bigger `move` (`crane-up`, `orbit-right`, `track-*`), add `punch` on the key word, `whip` between subjects |
| "make it faster/snappier" | split lines into shorter chunks (more cuts), faster VO speed (re-generate VO), fewer lines per shot |
| "captions out of sync" | re-run `bs.py align` (with `--alignment` if possible), or hand-edit `build/timing.json` for one line |
| "the joke doesn't land" | rewrite the line (story-formula.md), highlight the hinge word, add a beat: `...` + `punch` + `mood` flip or `stamp` |
| "characters look the same" | different `preset`, `shirt` colors, `hat`/`hair`, `shirtDesign` |
| "too dark at night" | more lamps in frame, closer shot (the camera fill light helps), `style.brightness: 1.1` |
| "sound effects too loud / annoying" | `bs.py mix --sfx-db -5`, or `"sfx": false` on that FX |
| "I want X (a new place/prop/action)" | check library.md first. If missing, extend the engine (library.md §9) and preview |

Re-render only what changed: delete just the affected frame range from `build/frames/` (or the whole folder if timing changed), then run `frames` again. It skips existing frames.

**When timing changes (new VO, edited lines), all frames are invalid:** `rm -rf build/frames` before re-rendering.

## Rendering long videos & 4 GB RAM / 64 GB Android speed mode
- **Fastest zero-quality-loss phone render (Android Chrome Hardware GPU + WebCodecs):**
  `node scripts/render.mjs browser <project> --clean`
  Uses your phone's real GPU + hardware H.264 WebCodecs (`720p @ 30fps`, full Bloom/DoF/color grade/motion blur/crowd walkers even when `--mobile` or `--lowram` is passed), Screen WakeLock, auto 4 GB queue cap (`maxQueue: 2` when `deviceMemory <= 4` or `--lowram`), and cleans temporary build caches afterward.
- **Fastest one-pass Termux / CPU fallback (4 GB / 64 GB optimized):**
  `node scripts/render.mjs fast <project> --mobile --clean`
  Renders internally at `540x960` (`--scale 0.75`) @ smooth `30fps` (`--post 0 --blur 0 --dof 0 --shadow low --workers 1`, lazy shader compile, skipping 12+ unused post-processing render targets in `engine.js` while keeping full color grade, full sky/stars/clouds, full crowd walkers, and `crf 18`), pipes directly to `ffmpeg` (`lanczos` + `cas=0.35` sharpen) for crisp `720p @ 30fps` MP4 output, caps x264 (`-threads 2 -rc-lookahead 10`) and headless Chrome (`--renderer-process-limit=1`, `512MB` V8 heap, no `/dev/shm` or shader disk cache), and deletes scratch build caches (`--clean`, or `node scripts/render.mjs clean <project>`). Add `--upscale 0` to keep `540p` or `--fps 24` for maximum CPU speed.
- **Fast desktop/GPU single-pass:** `node scripts/render.mjs fast <project> --fast --workers 3 --clean` (add `--hw` on macOS for VideoToolbox).
- **Resumable frame-by-frame inside a tool time limit:** `render.mjs frames --budget 240` is resumable across runs. `--workers 2` helps on 4+ core desktops (keep `--workers 1` on phones).

## Troubleshooting
| symptom | fix |
|---|---|
| `No Chrome/Chromium found` | `bash scripts/setup.sh`, or set `CHROME_PATH=/path/to/chrome` |
| `Engine error: ...` | the message names the file/line; usually invalid JSON in story.json (trailing comma, comments) |
| `Need Node 22+` | upgrade Node, or `npm i ws` inside `scripts/` |
| black or empty frames | WebGL failed: run without `--gpu` (software rendering), or update Chrome |
| `timing.json has N lines but story has M` | lines changed after alignment: re-run `bs.py align` or `bs.py estimate` |
| alignment clearly wrong | the VO doesn't match the lines (changed words), or there's music in the VO track. Fix the lines, use a clean voice, or use `--alignment`/`--srt` |
| ElevenLabs `Cannot reach` | the sandbox blocks the domain. Use the web-app path (A), or allow the domain in settings |
| very slow render | use `--scale` only for previews (final renders must be full size). Shorten the video, or use `--gpu` locally |


## Measuring camera smoothness
Run this after `check`. It prints each shot's peak camera speed in frame widths per second:
```bash
node scripts/render.mjs eval $PROJ --js "(()=>{const i=ENGINE.info(),f=i.fps,o=[];for(const s of i.shots){let m=0,p=null;for(let k=Math.ceil(s.start*f);k<Math.ceil(s.end*f);k++){const c=ENGINE.debugCam(k/f);if(p)m=Math.max(m,(Math.hypot(c.pos[0]-p.pos[0],c.pos[1]-p.pos[1],c.pos[2]-p.pos[2])+Math.hypot(c.look[0]-p.look[0],c.look[1]-p.look[1],c.look[2]-p.look[2])*.5)/(p.S||6)*f);p=c;}o.push((s.i+1)+':'+m.toFixed(2));}return o.join(' ')})()"
```
Reference-style pushes run at about 0.15–0.3. Flights and follow shots can reach about 2. Anything higher reads as jerky: lower `amount`, use a calmer preset, or lower `style.cameraSpeed`.
