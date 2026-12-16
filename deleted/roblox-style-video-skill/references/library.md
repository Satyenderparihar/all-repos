# Library — everything the engine can build

Names here are exact. If something you need is missing, see "Extending" at the bottom. Don't invent names: unknown names produce warnings in `render.mjs check`, and the thing silently falls back to a default.

## Contents
1. Sets and spots
2. Characters: presets, look options, expressions
3. Actions (body animation)
4. Props and animals
5. Camera: shot sizes, angles, sides, moves, whip, crash
6. Moods and transitions
7. FX: overlays and graphics
8. Sound events
9. Extending the engine

---

## 1. Sets and spots
Every set faces the camera from +z ("front"). A **spot** is a named place: `"spot": "sofa"`. Spots marked *(seat)* sit the actor down automatically. *(bed)* lays the actor down.

| set | what it is | spots |
|---|---|---|
| `plaza` | town square with fountain, lamps, benches, palms/pines, ocean, hills. `setOpts: {"stage": true}` adds a stone stage + wooden lectern | center, front, left, right, fountain, bench *(seat)*, podium (on stage), far |
| `street` | road, sidewalks, crosswalk, row of houses (windows light up at night), parked cars, traffic light | sidewalk, center, road, left, right, door, crosswalk |
| `living_room` | sofa (left, facing right), TV on right wall, rug, coffee table, lamp, shelf, window | sofa *(seat)*, sofa2 *(seat)*, center, tv, window, door |
| `bedroom` | bed (head toward back wall), nightstand + alarm clock, wardrobe, window, poster | bed *(bed)*, bedside, center, window, door |
| `classroom` | 6 desks, chalkboard on the front wall (behind camera), bulletin board, windows. `setOpts: {"board": "FRACTIONS\n3/8 + 5/12 = ?"}` | desk1…desk6 *(seat)*, teacher, board, center |
| `office` | 6 desks with glowing monitors, office chairs, city-view window, water cooler | desk1…desk6 *(seat, facing monitors)*, center, cooler, window |
| `farm` | grass, red barn, fence, hay bales, trees | barn, field, center, post (top of a fence post — put a rooster there), fence |
| `clinic` | dentist/doctor room: reclined chair, overhead lamp, cabinets, poster | chair *(seat, reclined)*, doctor, center, door |
| `city` | road with sidewalks, colorful apartment blocks, tall glass skyscrapers behind (windows glow at night), lamps, trees, cars, crosswalk. `setOpts: {"towers": 22}` | sidewalk, center, road, left, right, door, crosswalk, far |
| `court` | outdoor basketball court with two hoops, lines and fence, towers behind | center, hoop, hoop2, bench, sideline |
| `studio` | seamless colored backdrop (`setOpts: {"color": "#3a7bd5"}`) for talking-heads, title moments, abstract gags | center, left, right |

Positions can always be given directly: `"at": [x, y, z]`. In the plaza, the fountain is at the origin and the camera side is +z; actors usually stand around z = 6–10.

## 2. Characters

### Presets (`"preset": "..."`)
`kid` `girl` `boy` `dad` `mom` `grandma` `grandpa` `teacher` `mayor` `boss` `worker` `chef` `doctor` `dentist` `cop` `farmer` `gamer` `noob` `king` `robot` `villain`

Any cast name that isn't defined gets a random but consistent look, which is handy for extras (`"s1"`, `"kid2"`).

### Look options (override any preset)
```json
"hero": { "preset": "kid", "skin": "#f5cd30", "shirt": "#1fbf6a", "shirtDesign": "stripe", "accent": "#ffffff",
          "pants": "#2b4fb8", "shoes": "#ffffff", "sleeves": "long|short|none", "bottom": "pants|shorts|skirt",
          "hat": "cap", "hatColor": "#e8352e", "hair": "short", "hairColor": "#2a1a0e",
          "extras": ["glasses"], "beard": "#3b2716", "expr": "smile" }
```
- **shirtDesign**: `plain` `stripe` `stripes` `number:7` `letter:A` `star` `heart` `suit` (lapels + tie in `accent`) `hoodie` `overalls` `coat` (lab coat) `police` `chef` `tie` `skull` `tank`
- **hat**: `cap` `cap_back` `beanie` `top` `fedora` `hard` `crown` `chef` `police` `cowboy` `party` `bunny` (a hat hides the hair)
- **hair**: `short` `spiky` `bob` `pony` `long` `buns` `bun` `afro` `mohawk` `bald`
- **extras** (drawn on the face): `glasses` `shades` `stache` `blush` `freckles`
- **legs** (cast entry): `"legs": 4` makes legs 4× longer (0.03 = almost none, 120 = sky-high). Animate with actions `{"do": "grow", "to": 12, "dur": 1.5}` / `{"do": "shrink", "to": 1}`. Whole-body shots widen automatically to fit tall characters; for big growth, aim the camera at a fixed point (`"on": [x, y, z]`) so the legs move through a steady frame.
- **size** (cast entry): `"size": 0.42` scales the whole character, e.g. to ride in someone's backpack.
- **router**: `"router": true` puts a Wi-Fi router on the head.
- **body add-ons**: `"beard": color`, `"bowtie": color`, `"suspenders": color`, `"backpack": color`, `"cape": color`, `"headphones": color`, `"mask": true` (surgical), `"antenna": true`

### Expressions (`"expr"` or `{"expr": "shock", "at": ...}`)
`smile` `grin` `happy` `laugh` `smirk` `surprised` `shock` `scared` `sad` `cry` `angry` `furious` (red face) `sleepy` `asleep` `yawn` `strain` (red, sweating, holding it in) `sus` `love` `dead` `wink` `nervous` `blank` `evil` `cool` `disgust` `proud` `dizzy` `cringe` `talk`

Blinking is automatic (`"blink": false` turns it off). The mouth moves on its own during `talk`, `eat` and speech bubbles.

## 3. Actions
Put actions in an actor's `do` list: `{ "do": "clap", "at": "clap...", "dur": 0.6 }`. `at` is a time reference (see storyboard.md). `dur` is in seconds, or use `until`. Add `"hold": true` to freeze the final pose.

**Movement:** `walk` `run` `sneak` `slide` (each takes `"to": [x,y,z]` or a spot or another actor; duration comes from distance if omitted), `turn` (`"to": "front" | degrees | actor`). Actors face where they walk, then face the end direction (`"face"`).
**Base state:** `sit` `stand` `lie` `float`. Spots with seats/beds set these automatically.
**Visibility:** `appear` (pops in with a sound), `vanish` (pops out), `show`, `hide`.

| action | looks like | params |
|---|---|---|
| `clap` | hands meet repeatedly (sound on every clap) | `rate` (4.5), `high` (above head), `burst` (comic lines on the first claps; `"all"` for every clap) |
| `wave` | one arm waving | `arm`: `L`/`R` |
| `point` | arm points | `dir`: forward/up/left/right/side, `arm` |
| `cheer` | both arms up, bouncing | |
| `jump` | hop (boing sound) | |
| `dance` | arm pumps, hip sway | |
| `bow` | bends forward | |
| `slam` | raise + slam (gavel/fist, impact sound) | `times`, `arm` |
| `facepalm` `shrug` `think` `salute` `flex` `hug` `kneel` | as named | |
| `yawn` | arms up, yawn face | |
| `stretch` | arms up, rising | |
| `tremble` | holding it in, shaking with arms half up | |
| `shake` | small body shake | |
| `scared` | arms up shielding face, trembling | |
| `cry` | hands to face, sobbing | |
| `laugh` | leaning back, bouncing | |
| `nod` `headshake` | head only | |
| `look` | turns head | `yaw` (radians, + = actor's left), `down` |
| `talk` | gestures + mouth moves | |
| `hold` / `show` | arm(s) forward (combine with `"hold": "phone"` in the cast entry) | |
| `fall` / `faint` | topples over (thud), dead/dizzy face | `dir`: back/forward |
| `spin` | full spin | |
| `panic` | flailing, running in place | |
| `type` | typing on a keyboard | |
| `eat` | hand to mouth repeatedly | |
| `sleepstand` | asleep standing, head drooping | |
| `scroll` / `doomscroll` | hypnotic phone scrolling posture + rhythmic thumb flick | |
| `backflip` / `flip` | dramatic 360° mid-air somersault + squash landing | |
| `shockjump` / `startle` | cartoon leap-in-the-air recoil + flailing limbs + `shock` face | |
| `mindblown` | hands fly outward from head + `shock` face | |
| `dab` / `victory` | viral celebratory dab / arms-up win (`cool` face) | |
| `tiptoe` | exaggerated high-knee sneaking tiptoe | |
| `stomp` | angry single-foot stomp + body squash recoil | |
| `levitate` | eerie anti-gravity float + cycling limbs | |
| `wipeout` | spinning ragdoll knockback (`dizzy` face) | |
| `pose` | raw joint values (advanced) | `pose: { "aR": [-2.6, 0.5, 0], ... }` |

**Held items:** in a cast entry, `"hold": "phone"` or `{"type": "gavel", "arm": "R"}`.

## 4. Props and animals
Placed per shot: `"props": [{ "type": "chicken", "at": [4.5, 2.6, 2], "yaw": -30, "scale": 1, "color": "#8a3a1e" }]`
Movement: `"move": { "to": [x,y,z], "at": "line text", "dur": 1.5 }`.

`bigphone` (giant phone with a live feed + floating heart reaction: `speed` screens/s, negative = backward, `freeze` = time it stops, `off` = time it goes black; `at` is its bottom edge) `portal` (spinning glowing neon vortex ring: `color`, `inner`) `bomb` (ticking bomb with sparkling fuse) `ghost` (bobbing translucent spooky ghost) `rocket` (retro rocket with animated exhaust flame) `router` `bus` (school bus, front faces +x) `poster` (missing poster with a drawn kid: `skin`, `cap`, `shirt`, `number`, `text`, `pole: true` for a street pole) `bulb` `phone` `book` `paper` (`text`) `cup` `pizza` `trophy` `money` `gavel` `mic` `balloon` `cake` `alarm` (shaking alarm clock) `laptop` `sign` (`text`, a 3D signpost) `box` `ball` `car` (wheels spin; front faces +x, so use `yaw`) `chicken` `rooster` `dog` (wagging) `cat` `tv` `table` `chair` `podium` `bed` `tree` `rock` `sword`

## 5. Camera
```json
"camera": { "on": "hero", "shot": "medium", "angle": "eye", "from": "front-right", "move": "push", "amount": 0.22 }
```
- **on**: actor name, list of actors (`["a","b"]`, framed together), `"crowd"`, a spot name, or a point `[x,y,z]`
- **shot**: `extreme` (face) · `close` (head + shoulders) · `medium` (waist up, the workhorse) · `cowboy` · `full` (whole body) · `wide` · `establishing`
- **angle**: `eye` · `low` (heroic/authority, looks up) · `high` · `top` (near overhead) · `worm`
- **from**: side relative to where the subject faces: `front` `front-left` `front-right` `left` `right` `behind` `behind-left` `behind-right`, or degrees. `side` adds a small extra angle (default 10°).
- **move** (over the whole shot): `push` (default, slow dolly-in; this is what the reference style uses on almost every shot) · `pull` · `static` · `zoom-in` · `zoom-out` · `crane-up` · `crane-down` · `track-left` · `track-right` · `orbit-left` · `orbit-right` · `handheld`. `amount` scales it, `ease`: inout/in/out/linear.
- **whip** pan to another subject mid-shot, with motion blur: `"whip": { "to": "b", "at": "contagious.", "dur": 0.26, "shot": "medium" }`
- **crash** zoom (accelerating, motion blur, settles with a jolt) for endings: `"crash": { "at": "Oops.", "dur": 0.35, "shot": "close" }`
- **fine control**: `"look": [0, 0.5, 0]` nudges the aim, `"offset": [x,y,z]` nudges the camera, `"fov": 50`, `"roll": 5` (Dutch tilt), `"raw": { "from": {"pos":[],"look":[],"fov":50}, "to": {...} }` for a fully manual move.
- **punch** and **shake** are FX (section 7).

Vertical video is narrow: 2–3 people side by side already need `full`. When a shot looks cramped, go one size wider rather than moving actors.

### 5a. Reference camera (exact): the default look for storytime shorts
Measured shot by shot from a viral reference short: 22 shots in 38 s (0.7–3.9 s each, about 1.7 s on average), **hard cuts only**, constant-speed moves, no roll, no focus blur. About 14 of 22 shots are a steady push-in on a character facing the camera, and a few are big flights. Use these `ref-` presets as `"move"` and leave `"in"` as a cut. The engine keeps them exact: no indoor or close-up resizing.

| preset | reference shot | what it does | typical framing |
|---|---|---|---|
| `ref-push` | S9, S11, S13 | steady push-in, the workhorse | medium/full, eye level, character facing camera |
| `ref-push-slow` | S5, S8, S10, S12 | near-static beat | any; `"from": "behind"` for over-the-shoulder |
| `ref-push-ramp` | S14 | push into a close-up that speeds up | medium, ends close |
| `ref-drone-descend` | opener | drone starts high above the town looking straight down and lands on the hero; keeps its full size (not shortened). Give it about 2 s or more: delay the voice-over (see SKILL.md) if the first phrase is short | first shot, full, eye |
| `ref-flight-rise` | S1 | street level up over the town, horizon stays in view | opener, full/wide, eye |
| `ref-flyover` | S7, S22 | high, forward and down over a place or crowd | wide, high |
| `ref-elevate` | S16–18 | rise straight up alongside the subject | wide, high; `"amount"` to scale |
| `ref-pullback` | S2 | quick pull back from close, then drift | medium |
| `ref-creep` | S3 | low angle, push that builds up toward something | low |
| `ref-topdown` | S4 | overhead insert with slow zoom | `"angle": "top"` |
| `ref-insert` | S19 | close insert on an object or door | close/medium |
| `ref-truck` | S6 | short sideways move that slows down | wide |
| `ref-tilt-up` | S15 | snap tilt up to the sky, then hold | any |
| `ref-shake-push` | S20, S21 | panic: push with a slight shake | close |

Rhythm: open with `ref-flight-rise`, then mostly `ref-push` / `ref-push-slow` on faces, break it every 3–5 shots with a flight (`ref-flyover`, `ref-elevate`) or an insert (`ref-topdown`, `ref-insert`), and use `ref-push-ramp` / `ref-shake-push` for realizations and panic.

### 5b. Story beats: let the moment pick the camera (preferred)
Put `"beat"` on a shot and leave out the camera move. The engine picks a move, angle, shot size, transition and focus that fit both the moment and the set; anything you write in `"camera"` still wins.

| beat | use for | outdoors | indoors | focus blur |
|---|---|---|---|---|
| `establish` | opening a new place | crane-arc, high, wide | settle-push, high, full | no |
| `rule` | stating the town's rule | low-push, low angle | low-push, eye | no |
| `reveal` | showing what happened / what's there | pullback-reveal | small reveal | no |
| `realize` | "then I realized" | fast-push, medium | fast-push | yes |
| `fear` | scared, shocked | dolly-zoom, medium | dolly-zoom | yes |
| `tension` | sneaking, getting closer | creep-up, low | slow ramp push, low | light |
| `search` | looking everywhere | truck-through, high, wide | track-right | no |
| `chase` | running | flyby-right | track-right | no |
| `awe` | something huge or amazing | drone-rise, low, wide | creep-up | no |
| `crowd` | groups reacting | truck-through on the crowd | track-right | no |
| `calm` | quiet moment, dialogue | settle-push, medium | settle-push | light |
| `sfx` | a sound beat ("clap, clap") | fast-push, close | fast-push, close | yes |
| `overhead` | maps, objects, top-down gags | top-down, angle top | top-down | no |
| `punchline` | last line / deadpan | static + crash on the last line | same | no |

With a beat, the transition is automatic unless the shot sets `"in"`: a change of time of day gets `spin`, a change of set gets `zoomthrough`, same set is a cut.

**The camera always fits the story's staging (no forced moves):**
- Indoors, flying moves become room-sized (rise → small crane, flyby → track, swoop → arc), and all translations shrink by 30%.
- In `close`/`extreme` shots, translations shrink by 40%, so hands and props don't cover the face.
- Before rendering, the engine checks that the set doesn't block the character at the start, middle and end of the move. If it does, it tries other sides, angles and one size wider, and keeps the first clear view (check prints `camera adjusted {...}`). `"fit": false` turns this off.
- Someone lying down (bed, chair) is filmed from above unless you set an angle.

### 5c. Named camera moves (measured from viral storytime shorts)
The reference video had **11 camera moves in its first 10 seconds**. Each one is a named recipe you can use directly as `"move"`:

| # | recipe | what it does |
|---|---|---|
| 1 | `low-push` | low wide establishing shot, slow push |
| 2 | `jump-reframe` | quick reframe inside the same scene (pair with `"in": "zoom"`) |
| 3 | `crane-arc` | rises while arcing along the street |
| 4 | `drone-rise` | flies up into the sky, accelerating into the cut (auto motion blur) |
| 5 | `fast-push` | accelerating push-in on the subject |
| 6 | `pullback-reveal` | pulls back and up to show the context |
| 7 | `creep-up` | low angle, slow creeping tilt + push up toward something tall |
| 8 | `orbit-push` | circles the subject while closing in |
| 9 | `top-down` | overhead slow zoom with a slight turn (pair with `"angle": "top"`) |
| 10 | `settle-push` | calm interior beat, push that lands softly |
| 11 | `truck-through` | lateral move past things |

New single moves (stack them in a list, e.g. `"move": ["crane-up", "orbit-right", "push"]`): `arc-left/right`, `rise`, `swoop`, `fly-in`, `reveal`, `spiral-up/down`, `tilt-up/down`, `pan-left/right`, `dolly-zoom`, `flyby-left/right`. Extraordinary named recipes: `snap-zoom`, `whip-push`, `vertigo`, `orbit-dramatic`, `hero-reveal`, `crash-zoom`. All the original moves still work.

Easing (`"ease"`): `glide` (new default: never stops dead, so motion carries over the cut), `ramp` (speeds up into the cut), `settle` (lands softly on the subject), `snap`, plus the original `inout`, `in`, `out`, `linear`. Curved moves bank slightly (`"bank": deg` overrides). Fast moves (rise, swoop, fly-in, spiral, flyby) get motion blur automatically (`"mblur": false` turns it off).

### 5d. Focus (depth of field): only when the moment needs it
Off by default. It turns on from beats (realize, fear, sfx, tension, calm) or when you ask:
`"camera": { "focus": true }` (strength from shot size) · `"focus": 0.7` · rack focus between two people: `"focus": { "on": "hero", "to": "mom", "at": "Mom, dad,", "dur": 0.5 }` · `"focus": false` forces it off. `style.dofAmount` scales all focus blur; `style.dof: false` disables it.

## 6. Moods and transitions
- `"mood": "day" | "sunset" | "night"` per shot. Change it instantly with `{"mood": "night", "at": "..."}`, or flicker with `{"flicker": ["day","night"], "at": 0, "every": 0.22, "until": "end"}`. At night, lamps, windows, screens and the fountain light up, and stars and a moon appear.
- Shot entry `"in"`: `cut` (default) · `flash` (white flash) · `fade` (from black) · `zoom` (radial zoom-blur) · `whip` (horizontal smear) · `glitch`. Exit: `"out": "fade"`.
- Carry-over transitions (the previous shot's last frame moves into the new shot, so the motion continues through the cut): `zoomthrough` (zoom into the old shot, land in the new one) · `spin` (roll transition; `{"type": "spin", "dir": "left"}`) · `slide-up`, `slide-down`, `slide-left`, `slide-right` (push transition with smear) · `whip-up`, `whip-down`, `whip-left`, `whip-right` (fast snap whip-pan transitions). Optional `"dur"`.
- Explicit motion-blur window: `"blur": ["line text", "end"]`.

## 7. FX (overlays and graphics)
All FX live in the shot's `fx` list and take `at` (default: shot start).

| fx | what it does | sound |
|---|---|---|
| `{"punch": 0.2}` | fast zoom-in that holds (emphasis) | swish |
| `{"shake": 0.12, "dur": 0.28}` | camera shake (≥0.08 = impact) | impact |
| `{"mood": "night"}` / `{"flicker": [...]}` | lighting change | night_hit / day_chime |
| `{"bulb": "hero"}` | 3D light bulb pops above the head | ding |
| `{"sparkle": "hero"}` | sparkles around the head (or bulb) | sparkle |
| `{"glint": "hero"}` | one star glint near the face (great final beat) | sparkle |
| `{"burst": "hero"}` | comic impact lines at the hands | — |
| `{"sign": {"text": "NO\nYAWNING", "icon": "yawn", "slash": true}, "until": "end"}` | pop-in warning card at the top. Add `"instant": true` to carry it into the next shot without re-popping | pop |
| `{"stamp": "DENIED!"}` | rubber stamp slams in with screen shake | stamp |
| `{"icon": "zzz", "on": "hero", "dur": 1.2}` | floating icon above a head (or `"pos": [0.5, 0.3]` screen fraction) | depends on icon |
| `{"say": "Hello?", "on": "hero", "dur": 1.4}` | speech bubble; the actor's mouth moves | blip |
| `{"title": "3 YEARS LATER", "dur": 1.0, "style": "card" or "banner"}` | full-screen title card / top banner | whoosh / pop |
| `{"mind": {"text": "WAIT WHAT?!", "sub": "THINK ABOUT IT"}}` | pulsing electric brain + rotating halo + shockwaves | sparkle |
| `{"stat": {"from": 0, "to": 99, "suffix": "%", "label": "CAUGHT"}}` | Bento count-up card with glossy sweep & arc | ding |
| `{"poll": {"kicker": "TEST YOUR BRAIN", "text": "WOULD YOU DO IT?", "choices": ["YES", "NO"]}}` | interactive quiz card with live vote-bar fill | pop |
| `{"ticker": {"tag": "WARNING", "text": "RULE BROKEN"}}` | scrolling hazard-stripe alert banner | alert |
| `{"countdown": {"from": 3, "label": "ACT FAST"}}` | radial countdown timer with per-beat ripple | tick |
| `{"kinetic": {"words": ["NO", "WAY!"], "style": "starry"}}` | full-screen starry / comic sunburst word slam | whoosh |
| `{"rule": {"tag": "RULE #1", "text": "DON'T BLINK", "sub": "ZERO EXCEPTIONS"}}` | dark glass rule reveal card + animated bar | ding |
| `{"vs": {"left": "NORMAL", "right": "CHAOS"}}` | split comparison card with VS emblem | pop |
| `{"notif": {"app": "TOWN ALERT", "text": "DO NOT LOOK DOWN", "icon": "exclaim"}}` | sliding glass push notification banner | boop |
| `{"arrow": {"to": "hero", "label": "WATCH HIM"}}` | animated curve + dual crosshair reticle | pop_small |
| `{"speedlines": {"alpha": 0.5}}` | radial anime/action perimeter speed lines | whoosh |
| `{"shockwave": "hero"}` | expanding RGB shockwave ring centered on actor | impact |
| `{"flash": true}` / `{"fade": "in"\|"out", "dur": 0.4}` | white flash / black fade | flash |
| `{"sfx": "boing", "gain": 0.8}` | just a sound at that moment | — |

**Icons** (vector, no emoji font needed): `exclaim` `question` `interrobang` `zzz` `anger` `heart` `sweat` `dots` `note` `dollar` `star` `skull` `check` `cross` `stop` `fire` `bulb` `clap` `yawn` `sneeze` `laugh` `face` `sleep` `clock` `phone` `mind` `bolt`. Any other string is drawn as an emoji if the machine has an emoji font.

## 8. Sound events
The engine writes `build/events.json` (time, sound name, gain). `bs.py mix` places a file for each event. Lookup order: `<project>/sfx/<name>.(wav|mp3|…)` (yours win), then the built-in pack in `assets/sfx/`. Variants `name_1.wav`, `name_2.wav` are picked at random.

Built-in names: `stretch` `shrink` `swipe` (3 variants) `step_big` `whoosh` `whoosh_long` `swish` `pop` `pop_small` `poof` `ding` `sparkle` `clap` (3 variants) `applause` `impact` `thud` `stamp` `night_hit` `day_chime` `flash` `boing` `blip` `alert` `boop` `snore` `grr` `tick` `glitch` `riser`

Automatic sounds: `grow` plays `stretch`, `shrink` plays `shrink`, characters with `legs` >= 4 get `step_big` footsteps while walking, and every `bigphone` swipe plays `swipe` (`"sfx": false` on the prop silences it). `python scripts/sfx_extra.py` rebuilds these four sounds.

Every action/FX takes `"sfx": "name"` to swap its sound, `"sfx": false` to silence it, and `"gain": 0.6`. `style.cutSfx: true` adds a soft tick on every cut (`style.cutGain`).

## 9. Extending the engine
The engine is plain JavaScript in `engine/js/`, and Claude can add to it on request:
- new set → `sets.js` (copy a similar set; return `group`, `spots`, `setMood`)
- new prop/animal → `props.js` · new action → `poses.js` (`ACTIONS`) · new expression → `faces.js` (`EXPRESSIONS`, plus a drawing case for new eye/mouth types) · new hat/hair/shirt print → `characters.js` · new overlay → `overlays.js`, then wire it in `engine.js` (`frame()` for drawing, `events()` for its sound).

After any engine change, run `render.mjs check` and a `preview` before rendering.
