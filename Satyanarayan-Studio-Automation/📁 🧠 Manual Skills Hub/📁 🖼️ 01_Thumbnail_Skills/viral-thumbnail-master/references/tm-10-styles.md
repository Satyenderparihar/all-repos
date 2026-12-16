# Style 1: Dark Gradient

Person centered, giant text layered behind them, dark gradient background, high contrast, maximum impact.

## Visual signature
- Background: dark gradient (user's tone choice, or model decides)
- Type: ultra-bold, white or gradient, layered behind the person
- Foreground: a few tiny flat icons or 3D trinkets as accents
- Overall: high saturation, "organized chaos" energy

## Fixed
- Person: match image 1 facial features, half-body only
- Text partially occluded by the person/props for depth
- Safe zones per `formats.md` for the chosen format

## Variables
- Expression and pose
- Main visual element and its narrative action
- Title text
- Scattered foreground accents
- Exact background tones
- Font style and color

## Format adaptations
- **16:9** — person on one third, main prop on the other; text behind spans the full width; face 30–40% of height
- **9:16** — person lower half, text upper third layered behind the head; accents fall vertically
- **1:1** — person centered, text arcs behind head and shoulders
- **5:2** — person on one side (~30% width); text sits BESIDE the head filling the open side, still partially occluded by the shoulder for depth
- **3:4** — classic: person lower two-thirds, giant stacked text behind the upper body

## Prompt template

```
[FORMAT LINE from formats.md]

Match the [gender] facial features of image 1, keeping the face consistent, half-body only.

[Specific expression], [body position in frame], [what the left/right hand is doing],
[the main visual element's narrative action — what is happening between the person and the element],
[detailed description of the main element: shape / what's on it / size / static or moving],
(if image 2/3 exist: [image N] shown as [specific placement and presentation])

Giant text "[TITLE]" layered behind the person, [font style], [color treatment],
partially occluded by the person and the main element for visual depth

Background: [dark gradient tones], soft transition

All key elements respect the [format]'s safe zones per the format spec

A few tiny [theme-related accents] scattered in the foreground, very few, partially overlapping the text edges

Floating elements cast soft shadows, high saturation, an organized-chaos aesthetic
```
# Style 2: Flat Color

Cutout-look person on a solid flat background, clean and crisp, main prop pushed toward the camera with big-to-small perspective.

## Visual signature
- Background: one flat solid color (user's choice or model decides), no gradients
- Type: partially occluded by the main prop for depth
- Foreground: a few flat icons with soft shadows
- Overall: high-saturation subject, low-saturation background, clear contrast

## Fixed
- Person: match image 1 facial features, half-body only
- Background strictly flat — no gradient
- Safe zones per `formats.md` for the chosen format

## Variables
- Expression and pose
- Main prop
- Title text
- Background solid tone
- Font style and color

## Format adaptations
- **16:9** — person one side, prop thrusting from the other toward camera; text along the top
- **9:16** — prop thrusts downward-forward from the upper half, person below; text at top
- **1:1** — person centered, prop diagonal across the frame toward a corner
- **5:2** — person one side, prop flying horizontally across the open side under the title
- **3:4** — prop pushed up toward camera over the person's shoulder, text at top

## Prompt template

```
[FORMAT LINE from formats.md]

Match the [gender] facial features of image 1, keeping the face consistent, half-body only.

[Specific expression], [body pose], [hand action: pushing forward / holding up / presenting],
[the main prop] fills a large share of the frame with visible motion blur and strong
big-to-small perspective toward the camera,
[detailed description of the prop: appearance / what's on it / material],
(if image 2 exists: [the prop/screen] displays the content of image 2, minimal and clean)

Background: [solid tone], simple flat color, no gradient anywhere

Oversized text "[TITLE]" at the [top/center] of the frame, [font style], [color treatment],
partially occluded by the main prop for visual depth

A few tiny flat [theme-related icons] scattered in the foreground with soft shadows,
partially overlapping the text edges

High-saturation subject against a low-saturation background, crisp contrast

All key elements respect the [format]'s safe zones per the format spec
```
# Style 3: Product Hero

A UI screenshot or product image dominates the frame; the person is small and guides the eye toward it. First choice when the user has asset images.

## Visual signature
- Product/screenshot: 60–70% of the frame, crisp on a light backing, details readable
- Person: small, beside the product, gesturing or looking toward it
- Background: light or neutral so the product is the absolute star
- Type: dark text on the product's edge, or light text over a dark zone

## Fixed
- Person: match image 1, small scale, guiding pose
- Image 2 (product/screenshot) is required for this style
- Safe zones per `formats.md` for the chosen format

## Variables
- Person's position and gesture
- How the product is presented (floating / unfolding beside the person / filling the backdrop)
- Title placement
- Background tone
- Font style

## Format adaptations
- **16:9** — product owns one two-thirds side, person in the remaining third pointing inward; title along the top of the product
- **9:16** — product upper two-thirds, person below looking/pointing up; title between them
- **1:1** — product centered filling most of the square, person in a lower corner
- **5:2** — product as a wide panel on one side (~55% width), person at its edge, title on the open side
- **3:4** — product upper 65%, person lower third gesturing up, title over the product's top edge

## Prompt template

```
[FORMAT LINE from formats.md]

Match the [gender] facial features of image 1, keeping the face consistent, half-body, small scale.

Person positioned at the [left/right] side, roughly 25% of the frame,
[specific guiding gesture: hand extended toward / body angled toward], [specific expression],
gaze directed at the main visual,

Image 2 as the main visual, roughly 65% of the frame, [presentation: floating in space /
unfolding beside the person / filling the backdrop],
[what parts of image 2's content are clearly visible, light or dark backing, how it's laid out],
(if image 3 exists: image 3 as [specific position and presentation])

"[TITLE]", [font style], [color treatment], set against the product's [top/side] edge for depth

Background: [light/neutral tone that keeps the product dominant]

All key elements respect the [format]'s safe zones per the format spec, soft shadows, layered depth
```
# Style 4: Comparison Cards

The person holds two contrasting cards — one pushed big and bright toward the camera, one small and dim behind. Built for before/after and good/bad content.

## Visual signature
- Foreground card: big, bright, motion-blurred, dominating
- Background card: small, dim, receding
- Person: centered between them, strong expression
- Background: dark gradient setting off the card contrast

## Fixed
- Person: match image 1
- The two cards read as an unmistakable pair: one bright/big, one dim/small
- Safe zones per `formats.md` for the chosen format

## Variables
- What each card shows and the axis of comparison
- Expression
- Card design
- Title text
- Background tones
- Font style

## Format adaptations
- **16:9** — cards left and right of the person, bright card larger and nearer the camera
- **9:16** — cards STACK vertically: dim card upper, bright card lower thrusting at the camera, person between
- **1:1** — cards diagonal (dim upper-left, bright lower-right), person centered
- **5:2** — cards side by side across the width, person's head between them; title above the bright card
- **3:4** — classic: dim card up-left at distance, bright card pushed at the camera from the right hand

## Prompt template

```
[FORMAT LINE from formats.md]

Match the [gender] facial features of image 1, keeping the face consistent, half-body only.

[Expression with strong contrast energy: smug / shocked / recommending], person centered,
one hand holding a [small / dim / worn] card at a distance,
the card reading "[CARD B text — the before / bad side]", [card B visual description],
the other hand shoving a [large / bright / glowing] card toward the camera,
the card reading "[CARD A text — the after / good side]", [card A visual description],
the foreground card fills a large share of the frame with visible motion blur and strong
big-to-small perspective, [explicit contrast relationship between the two cards],

Giant text "[TITLE]" layered behind the person, [font style], [color treatment], creating depth

Background: [dark tones that set off the cards]

All key elements respect the [format]'s safe zones per the format spec

Floating elements cast soft shadows; small foreground accents partially overlap the text edges
```
# Style 5: Minimal Whitespace

Large empty space, the title is the sole visual hammer, the person appears lightly. Restraint is the design.

## Visual signature
- Background: light/white, whitespace covering most of the frame
- Person: small (20–25%), tucked to a corner or side
- Type: large and clean, owning the whitespace — the only focal point
- Overall: almost no extra elements; restraint first

## Fixed
- Person: match image 1, small scale, one side or bottom
- Whitespace > 60% of the frame
- Safe zones per `formats.md` for the chosen format

## Variables
- Person's position (left / right / bottom)
- Whitespace tone (white / off-white / light gray)
- Title placement and arrangement
- Font style (light-to-medium weight — never ultra-bold)

## Format adaptations
- **16:9** — person lower corner, title floating in the upper-opposite whitespace field
- **9:16** — person bottom fifth, title in the central band (respect top UI zone), whitespace flowing between
- **1:1** — person bottom-corner, title upper-center, generous even margins
- **5:2** — the format's natural fit: person at one end, one clean title line across the open field
- **3:4** — person lower third, tall whitespace above with the title floating high

## Prompt template

```
[FORMAT LINE from formats.md]

Match the [gender] facial features of image 1, keeping the face consistent, half-body, small scale.

Person positioned at the [lower-left / lower-right / one side], roughly 20% of the frame,
[simple pose], [light expression — nothing exaggerated], gaze or body angled toward the open space,

A large [white / off-white / light gray] whitespace field fills the [opposite side / upper area],
oversized text "[TITLE]" as the centerpiece of the whitespace, [font style, light-to-medium weight],
[dark tone], generous letter spacing, breathing room,
[if a subtitle exists: one small gray line beneath the title],

Background: overall [light tone], minimal, no decoration

Restrained composition — the whitespace is part of the design; all key elements respect
the [format]'s safe zones per the format spec
```
# Style 6: Poster Collage

Multiple reference images layered with explicit foreground/midground/background relationships — rich, deep, narrative. For content with plenty of assets.

## Visual signature
- Foreground: the largest asset or person, with depth-of-field and shadow
- Midground: the person or secondary assets, overlapping the foreground
- Background: blurred supporting assets — rich but not competing
- Type: pressed between layers, white or outlined
- Background field: dark, setting off the layers

## Fixed
- Person: match image 1
- At least one extra asset (image 2) recommended
- Safe zones per `formats.md` for the chosen format

## Variables
- Which element sits in which layer
- How layers overlap
- Title text
- Background tones
- Font style

## Format adaptations
- **16:9** — layers spread horizontally: foreground element one side, person mid-frame, background cards fanned behind
- **9:16** — layers stack vertically with the foreground element lowest and nearest
- **1:1** — radial layering around a centered person
- **5:2** — REDUCE to two layers (person + one foreground element) plus background wash; more turns to noise at banner height
- **3:4** — classic: three full layers, background cards scattered tall

## Prompt template

```
[FORMAT LINE from formats.md]

Match the [gender] facial features of image 1, keeping the face consistent, half-body only.

[Specific expression], [pose and position],

Foreground: [detailed foreground element: size, position, visual detail], roughly [share] of the
frame, soft shadow and a floating feel,
Midground: the person, overlapped by the foreground element ([which body part is occluded]),
Background: [background elements, lightly blurred, brief content note], [count] of them,
loosely scattered as a backdrop layer,
explicit occlusion between layers building depth,

Giant text "[TITLE]", [font style], [color treatment — white or outlined recommended],
pressed between the person and the foreground layer, occluded by multiple layers

Background field: [deep, steady tones setting off the layers]

All key elements respect the [format]'s safe zones per the format spec; floating elements cast
soft shadows; strong layered depth
```
# Style 7: Side Subject

Person to one side, the opposite side left wide open for the title. Big, calm, editorial.

## Visual signature
- Person: one side, 25–35% of frame width, gaze angled toward the open space
- Open field: 60–70% of the frame, filled by the title — large and forceful
- Background: neutral or light, staying out of the way
- Type: dark, large; stacked or single-line arrangements both work

## Fixed
- Person: match image 1, left or right side, 25–35% width
- Ample open space opposite the person
- Safe zones per `formats.md` for the chosen format

## Variables
- Person on the left or right
- Open-field background tone
- Title arrangement (single line / two lines / big-small pairing)
- Font style

## Format adaptations
- **16:9** — person one third, title filling the remaining two thirds mid-height
- **9:16** — "side" becomes "bottom": person lower third, title owning the central band above
- **1:1** — person off-side but tighter (~35% width), title stacked in the remaining column
- **5:2** — this style's natural home: person at one end, one massive title line across the rest
- **3:4** — person one side full-height, title stacked vertically in the open column

## Prompt template

```
[FORMAT LINE from formats.md]

Match the [gender] facial features of image 1, keeping the face consistent, half-body only.

Person positioned at the [left/right] side, roughly 30% of the frame width, [specific pose],
[specific expression], gaze and body angled naturally toward the open side,

The [opposite side], roughly 65% of the frame, is open space,
oversized text "[TITLE]" filling the open area, [font style], [dark tone],
[arrangement: single line / two stacked lines / large main word with smaller second line],
[if a supporting line exists: one small gray line beneath the title],

Background: [neutral or light tone, soft overall]

Comfortable breathing room between the person and the text — nothing crowded; all key elements
respect the [format]'s safe zones per the format spec
```
# Style 8: Back View

The person faces away from the camera — no face shown. Creates projection and possibility. For aspirational, motivational, new-beginnings content.

## Visual signature
- Person: seen from behind — back of head, shoulders, back; posture carries motion
- Ahead of them: the goal or main visual element they face
- Background: open, expansive, deep
- Type: above the person, loose and airy

## Fixed
- Person: image 1's build/hair from behind, face never shown
- Safe zones per `formats.md` for the chosen format
- Expression question is skipped for this style

## Variables
- Pose and action (arms raised / head tilted up / mid-stride)
- The main visual ahead/above
- Title text
- Background tones (usually deep, for expansiveness)
- Font style

## Format adaptations
- **16:9** — person lower-third off-center, vista and main element spreading wide ahead
- **9:16** — the format's natural fit: person at the bottom, the destination rising above them
- **1:1** — person bottom-center, element and title stacked above
- **5:2** — person small at one end, the open landscape running the width; title mid-air
- **3:4** — classic: person lower third, tall space above holding the destination and title

## Prompt template

```
[FORMAT LINE from formats.md]

A [gender] figure seen from behind — back of the head, shoulders and back visible, hair detail
crisp, face never visible,

[Specific action: gazing ahead / arms spread / walking forward], [posture with a sense of motion],
ahead of [or above] the figure: [detailed main element: content / size / state / motion],
[the spatial relationship between figure and element],

Giant text "[TITLE]" [above the figure / flanking them], [font style], [color treatment],
loose letter spacing, strong contrast against the background,

Background: [expansive deep gradient with depth and openness]

The frame carries a sense of [release / departure / arrival]; all key elements respect
the [format]'s safe zones per the format spec
```
# Style 9: Partial Presence

Only a hand, half a face, or a profile edge enters the frame — the product or text is the absolute star; the person is just a witness.

## Visual signature
- Product/screenshot: dominates the frame, sharp, details readable
- Person: partial, 15–25% at a frame edge, never competing
- Background: light/neutral keeping the product crisp
- Type: against the product's top or side, dark or white

## Fixed
- Person: image 1, partial only (hand / half-face / profile)
- Safe zones per `formats.md` for the chosen format

## Variables
- Which part appears (hand / half-face / profile)
- The partial action (tapping / touching / pointing / holding)
- The product's detailed presentation
- Title text
- Background tone
- Font style

## Format adaptations
- **16:9** — hand entering from a lower corner toward the product at center-right; title upper-left
- **9:16** — product center, hand entering from the bottom edge, title top
- **1:1** — product centered, half-face or hand at one edge
- **5:2** — product as a wide panel, fingertips entering from below; title on the open side
- **3:4** — classic: product upper 70%, hand from the bottom edge, title over the product

## Prompt template

```
[FORMAT LINE from formats.md]

The frame is dominated by [detailed description of the product / screenshot / card: layout /
colors / key visible information], roughly [share] of the frame, on a [white / tone] backing,
sharp and crisp,
(if image 2 exists: the main visual is image 2, [presentation]),

At the [lower-right corner / left edge / bottom edge], a partial appearance:
image 1's [hand in close-up / half-face / profile edge],
[the partial action: index finger touching / picking up / pointing at a specific spot],
[partial-presence detail: hand pose / face angle / distance from the main visual],

"[TITLE]", [font style], [color treatment], set against the [top / side / bottom] of the main visual

Background: [light / neutral tone keeping the product the absolute focus]

The product is the star; the person is only a witness; all key elements respect the [format]'s
safe zones per the format spec
```
