---
name: english-fonts
description: Complete reference for English (Latin script) fonts: Google Fonts, system fonts, pairings, CSS/Word/PDF usage, licensing and troubleshooting. Use whenever choosing, pairing, embedding or fixing fonts in a document, web page, PDF, slide deck, app or design.
---

# English Fonts Skill

A full reference for Latin-script fonts: what exists, when to use each, how to apply them, and how to fix common problems. Nothing is left out on purpose; use the section index to jump around.

## Index

1. When to use this skill
2. Font classification
3. Sans-serif fonts
4. Serif fonts
5. Slab serif fonts
6. Monospace / code fonts
7. Display / headline fonts
8. Handwriting / script fonts
9. System fonts by platform
10. Web-safe font stacks
11. Font pairings
12. Choosing by use case
13. Web usage (HTML / CSS / Tailwind)
14. Documents, slides, PDF, design tools
15. Typography rules
16. Hindi + English mixed text
17. Licensing
18. Troubleshooting
19. Checklist
20. Instructions for Claude

---

## 1. When to use this skill

- Picking a font for a website, app, document, poster, resume, slide deck or logo
- Pairing a heading font with a body font
- Fixing missing, wrong or ugly fonts in PDF/Word/web output
- Setting up font stacks with proper fallbacks
- Checking licensing before commercial use

---

## 2. Font classification

| Type | Look | Typical feeling |
|---|---|---|
| Sans-serif | No small strokes at letter ends | Modern, clean, neutral |
| Serif | Small strokes (serifs) at ends | Traditional, trustworthy, bookish |
| Slab serif | Thick, block-like serifs | Strong, sturdy, editorial |
| Monospace | Every letter same width | Technical, code, typewriter |
| Display | Decorative, attention-grabbing | Expressive, for large sizes only |
| Script / handwriting | Looks hand-drawn or calligraphic | Personal, elegant, casual |

Other terms: **weight** (thin to black), **width** (condensed, normal, expanded), **x-height** (height of lowercase), **variable font** (one file, many weights), **ligature** (joined letters like fi), **kerning** (space between pairs), **tracking** (overall letter spacing), **leading** (line spacing).

---

## 3. Sans-serif fonts (body text and UI)

### Google Fonts
| Font | Character | Best for |
|---|---|---|
| **Inter** | Neutral, very readable on screens | UI, dashboards, apps, body text |
| **Roboto** | Familiar, friendly | Android, web apps |
| **Open Sans** | Humanist, highly readable | Long web text, blogs |
| **Lato** | Warm, semi-rounded | Business sites, presentations |
| **Montserrat** | Geometric, wide, bold | Headings, branding |
| **Poppins** | Geometric, rounded, friendly | Startups, landing pages |
| **Nunito / Nunito Sans** | Rounded, soft | Friendly apps, education |
| **Source Sans 3** | Clean, Adobe quality | Documents, UI |
| **Work Sans** | Grotesque, versatile | Headings and body |
| **DM Sans** | Low contrast geometric | Modern products |
| **Manrope** | Modern, tech feel | SaaS, landing pages |
| **Plus Jakarta Sans** | Contemporary, polished | Startups, finance |
| **Outfit** | Geometric, clean | Branding, headings |
| **Raleway** | Elegant, thin weights | Fashion, headings |
| **Rubik** | Slightly rounded corners | Playful tech |
| **Karla** | Quirky grotesque | Blogs, portfolios |
| **Mulish** | Minimal | Clean sites |
| **Quicksand** | Rounded, light | Kids, casual |
| **Josefin Sans** | Vintage geometric | Elegant headings |
| **Barlow** | Slightly rounded, industrial | Sports, tech |
| **Oswald** | Condensed, tall | Headlines, posters |
| **Bebas Neue** | Condensed caps only | Posters, titles |
| **Fira Sans** | Clear, engineered | Interfaces, code-adjacent |
| **IBM Plex Sans** | Corporate, technical | Enterprise, documentation |
| **Noto Sans** | Huge language coverage | Multilingual products |
| **PT Sans** | Neutral, public-friendly | Documents |
| **Ubuntu** | Distinct, friendly | Linux/tech themes |
| **Cabin** | Humanist | Readable web text |
| **Titillium Web** | Techy, squarish | Gaming, tech |
| **Exo 2** | Futuristic | Sci-fi, gaming |
| **Heebo** | Roboto-like | UI |
| **Public Sans** | Government-grade clarity | Official sites |
| **Lexend** | Designed for reading ease | Accessibility, learning |
| **Albert Sans** | Clean, modern | Brand sites |
| **Figtree** | Friendly, geometric | Product UI |
| **Sora** | Techy, wide | Web3, tech |
| **Urbanist** | Geometric | Modern branding |
| **Space Grotesk** | Quirky, techy | Startups, portfolios |
| **Archivo** | Grotesque, many widths | Headlines to body |
| **Hind** | Clean, also supports Devanagari | Mixed Hindi/English |

### Popular non-Google sans-serifs
Helvetica, Arial, Futura, Gill Sans, Avenir, Proxima Nova, Gotham, SF Pro (Apple), Segoe UI (Microsoft), Calibri, Verdana, Tahoma, Trebuchet MS, Univers, Frutiger, Myriad Pro, DIN, Akzidenz-Grotesk.

---

## 4. Serif fonts (books, articles, formal)

| Font | Character | Best for |
|---|---|---|
| **Playfair Display** | High contrast, elegant | Headlines, magazines |
| **Merriweather** | Sturdy, screen-friendly | Long reading on web |
| **Lora** | Calligraphic, balanced | Blogs, essays |
| **Libre Baskerville** | Classic Baskerville | Books, formal |
| **Cormorant / Cormorant Garamond** | Delicate, display-like | Elegant headings |
| **EB Garamond** | Classic Garamond | Books, literature |
| **Crimson Text / Crimson Pro** | Book-style | Print-like reading |
| **PT Serif** | Neutral, readable | Documents |
| **Source Serif 4** | Clean, modern serif | Articles, docs |
| **Noto Serif** | Wide language support | Multilingual |
| **Spectral** | Screen-first serif | Long reading |
| **Bitter** | Sturdy, contemporary | Blogs, UI text |
| **Cardo** | Scholarly | Academic, classical |
| **Libre Caslon** | Traditional | Formal documents |
| **Old Standard TT** | Old-style, scholarly | Literary |
| **DM Serif Display / Text** | High-contrast display | Headings |
| **Fraunces** | Soft, quirky variable serif | Branding, editorial |
| **Newsreader** | Editorial | News, long reading |
| **Literata** | Made for e-readers | Ebooks |
| **Gelasio** | Georgia-like | Georgia alternative |
| **Vollkorn** | Dark, strong text | Books |
| **Alegreya** | Calligraphic rhythm | Literature |
| **Domine** | Optimized for body on screen | Web text |
| **Cinzel** | Roman capitals | Titles, logos, film-style |
| **Abril Fatface** | Ultra bold didone | Big headlines |
| **Bodoni Moda** | Didone, fashion | Fashion, luxury |

### Popular non-Google serifs
Times New Roman, Georgia, Garamond, Palatino, Baskerville, Caslon, Cambria, Book Antiqua, Bookman, Didot, Minion Pro, Sabon, Century Schoolbook.

---

## 5. Slab serif fonts

Roboto Slab, Zilla Slab, Arvo, Rokkitt, Crete Round, Josefin Slab, Slabo, Bitter, Aleo, Glegoo, Patua One, Alfa Slab One (very bold), Courier-style slabs, Rockwell, Clarendon.

---

## 6. Monospace / code fonts

| Font | Notes |
|---|---|
| **JetBrains Mono** | Made for coding, ligatures, very readable |
| **Fira Code** | Popular, programming ligatures |
| **Source Code Pro** | Clean, Adobe |
| **IBM Plex Mono** | Technical, consistent with Plex family |
| **Roboto Mono** | Matches Roboto |
| **Inconsolata** | Compact |
| **Space Mono** | Retro, quirky |
| **Ubuntu Mono** | Friendly |
| **Cousine** | Metric-compatible with Courier New |
| **DM Mono** | Light, modern |
| **Geist Mono** | Vercel's, modern |
| **Hack** | Designed for source code |
| **Cascadia Code / Cascadia Mono** | Windows Terminal default |
| **Consolas** | Windows, VS Code |
| **Menlo / Monaco / SF Mono** | macOS |
| **Courier New** | Universal typewriter style |
| **Anonymous Pro** | Retro, readable |
| **Overpass Mono** | Open, clear |

Tips: use 1.4 to 1.6 line-height, enable ligatures only if the reader likes them, and distinguish 0/O and 1/l/I.

---

## 7. Display / headline fonts (large sizes only)

Bebas Neue, Anton, Oswald (bold), Abril Fatface, Alfa Slab One, Bungee, Righteous, Fredoka, Lilita One, Passion One, Black Ops One, Staatliches, Archivo Black, Rubik Mono One, Monoton, Orbitron, Audiowide, Press Start 2P (pixel), Permanent Marker, Bangers (comic), Shrikhand, Chango, Titan One, Luckiest Guy, Cinzel Decorative, Playfair Display Black, Unbounded, Syne, Climate Crisis, Rubik Glitch.

Rule: never use display fonts for body text.

---

## 8. Handwriting / script fonts

| Font | Style |
|---|---|
| **Pacifico** | Retro brush script |
| **Dancing Script** | Casual cursive |
| **Great Vibes** | Formal calligraphy |
| **Satisfy** | Brush casual |
| **Lobster** | Bold retro script |
| **Caveat** | Natural handwriting |
| **Shadows Into Light** | Light handwriting |
| **Indie Flower** | Playful |
| **Amatic SC** | Thin condensed hand-drawn |
| **Permanent Marker** | Marker |
| **Kaushan Script** | Brush |
| **Sacramento** | Thin monoline script |
| **Parisienne** | Elegant formal |
| **Allura** | Wedding style |
| **Alex Brush** | Calligraphy |
| **Courgette** | Casual script |
| **Cookie** | Soft script |
| **Yellowtail** | Retro signage |
| **Homemade Apple** | Pen handwriting |
| **Reenie Beanie** | Scribble |
| **Rock Salt** | Rough marker |
| **Gloria Hallelujah** | Neat hand |
| **Nanum Pen Script** | Quick pen |

Use sparingly: logos, invitations, accents. Never for long paragraphs.

---

## 9. System fonts by platform

| Platform | Fonts |
|---|---|
| **Windows** | Segoe UI, Calibri, Cambria, Arial, Times New Roman, Verdana, Tahoma, Trebuchet MS, Georgia, Consolas, Courier New, Candara, Corbel, Constantia, Impact, Comic Sans MS, Lucida Sans, Palatino Linotype, Sitka |
| **macOS / iOS** | SF Pro, SF Compact, New York, Helvetica Neue, Helvetica, Avenir, Avenir Next, Georgia, Palatino, Menlo, Monaco, SF Mono, Futura, Gill Sans, Optima, Baskerville, Didot, Hoefler Text, American Typewriter, Marker Felt |
| **Android** | Roboto, Noto Sans, Noto Serif, Droid Sans Mono, Google Sans (on Pixel) |
| **Linux** | DejaVu Sans / Serif / Mono, Liberation Sans / Serif / Mono, Ubuntu, Cantarell, Noto, FreeSans, FreeSerif |

### System UI font stack (no download needed)
```css
font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif;
```

---

## 10. Web-safe font stacks (always available)

```css
/* Sans */
font-family: Arial, Helvetica, sans-serif;
font-family: Verdana, Geneva, sans-serif;
font-family: Tahoma, Geneva, sans-serif;
font-family: "Trebuchet MS", Helvetica, sans-serif;
font-family: "Segoe UI", Roboto, sans-serif;

/* Serif */
font-family: "Times New Roman", Times, serif;
font-family: Georgia, "Times New Roman", serif;
font-family: Garamond, "Times New Roman", serif;
font-family: "Palatino Linotype", "Book Antiqua", Palatino, serif;

/* Mono */
font-family: "Courier New", Courier, monospace;
font-family: Consolas, Menlo, Monaco, "Courier New", monospace;

/* Display / casual */
font-family: Impact, Charcoal, sans-serif;
font-family: "Comic Sans MS", cursive;
```

---

## 11. Font pairings (heading + body)

| Heading | Body | Mood |
|---|---|---|
| Playfair Display | Source Sans 3 | Elegant editorial |
| Montserrat | Merriweather | Strong + readable |
| Poppins | Inter | Modern startup |
| Oswald | Lato | Bold news/sports |
| Raleway | Open Sans | Clean business |
| Lora | Roboto | Friendly blog |
| Cormorant Garamond | Montserrat | Luxury, fashion |
| Abril Fatface | Lato | High-impact magazine |
| DM Serif Display | DM Sans | Contemporary brand |
| Space Grotesk | Inter | Tech / SaaS |
| Fraunces | Work Sans | Warm, quirky brand |
| Roboto Slab | Roboto | Sturdy, documentation |
| Bebas Neue | Open Sans | Poster / event |
| Cinzel | EB Garamond | Classical, film |
| Pacifico | Nunito | Fun, casual |
| Caveat | Karla | Personal journal |
| IBM Plex Sans | IBM Plex Serif | Corporate, consistent |
| Merriweather | Open Sans | Long-form reading |
| Archivo Black | Archivo | Bold, same-family |
| Lexend | Source Serif 4 | Accessible learning |

Pairing rules: contrast one trait (serif vs sans, bold vs light), keep to **2 fonts, 3 at most**, and match x-height and mood.

---

## 12. Choosing by use case

| Use case | Recommended |
|---|---|
| Website body | Inter, Open Sans, Source Sans 3, Lato, Roboto |
| Landing page headline | Poppins, Montserrat, Manrope, Space Grotesk |
| App / dashboard UI | Inter, Roboto, SF Pro, Segoe UI, Figtree |
| Blog / long articles | Lora, Merriweather, Source Serif 4, Spectral |
| Ebook / print book | EB Garamond, Crimson Pro, Literata, Baskerville |
| Resume / CV | Calibri, Lato, Source Sans 3, Garamond, Georgia |
| Legal / formal letter | Times New Roman, Georgia, Cambria, Libre Baskerville |
| Academic paper | Times New Roman 12pt, Computer Modern, Source Serif |
| Presentation slides | Montserrat, Lato, Poppins, Calibri (min 24pt body) |
| Poster / banner | Bebas Neue, Anton, Oswald, Abril Fatface |
| Logo / branding | Montserrat, Playfair, Raleway, Cinzel, custom |
| Wedding / invite | Great Vibes, Cormorant Garamond, Playfair, Allura |
| Kids / education | Nunito, Quicksand, Fredoka, Baloo, Lexend |
| Code editor / docs | JetBrains Mono, Fira Code, Source Code Pro |
| Dyslexia-friendly | Lexend, OpenDyslexic, Atkinson Hyperlegible |
| Accessibility generally | Atkinson Hyperlegible, Lexend, Verdana |
| Gaming / sci-fi | Orbitron, Exo 2, Audiowide, Rajdhani |
| News / magazine | Playfair, Merriweather, Newsreader, Georgia |
| Government / official | Public Sans, Arial, Noto Sans, Source Sans 3 |
| Fashion | Bodoni Moda, Didot, Cormorant, Raleway |

---

## 13. Web usage

### 13.1 Google Fonts link

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">
```

### 13.2 CSS

```css
:root {
  --font-body: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --font-heading: "Playfair Display", Georgia, "Times New Roman", serif;
  --font-mono: "JetBrains Mono", Consolas, Menlo, "Courier New", monospace;
}

body {
  font-family: var(--font-body);
  font-size: 16px;
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}

h1, h2, h3 { font-family: var(--font-heading); line-height: 1.2; }
code, pre { font-family: var(--font-mono); }
```

### 13.3 Self-hosting (@font-face)

```css
@font-face {
  font-family: "Inter";
  src: url("/fonts/Inter-Variable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}
```

### 13.4 Variable fonts

```css
font-variation-settings: "wght" 650;
font-weight: 650;
```

### 13.5 Tailwind

```js
// tailwind.config.js
theme: {
  extend: {
    fontFamily: {
      sans: ['Inter', 'system-ui', 'sans-serif'],
      serif: ['"Playfair Display"', 'Georgia', 'serif'],
      mono: ['"JetBrains Mono"', 'monospace'],
    },
  },
}
```

### 13.6 Performance

- Load only the weights you use (usually 2 to 4)
- Use `font-display: swap` to avoid invisible text
- Prefer **WOFF2**
- Preload the main font: `<link rel="preload" as="font" type="font/woff2" crossorigin href="...">`
- Variable fonts reduce the number of files
- Subset fonts (Latin only) when self-hosting

---

## 14. Documents, slides, PDF, design tools

### Word / Google Docs / LibreOffice
- Choose font from the Font menu; Google Docs: **More fonts** to add Google Fonts
- Use **Styles** (Heading 1, Normal) to change fonts everywhere at once
- If sharing a .docx, either embed fonts (Word: File > Options > Save > Embed fonts) or stick to common fonts (Calibri, Arial, Times New Roman, Cambria, Georgia)

### PowerPoint / Keynote / Slides
- Titles 36 to 44pt, body 24pt or more
- Maximum 2 font families
- Fonts are not embedded automatically on other computers; use common fonts or export to PDF

### PDF (Python)
- **ReportLab**: register TTF with `pdfmetrics.registerFont(TTFont("Inter", "Inter.ttf"))`
- **WeasyPrint / Chromium**: use CSS `@font-face`, which is the easiest route
- **Matplotlib**: `plt.rcParams["font.family"] = "Inter"`; check with `fc-list`
- Always embed fonts to avoid substitutions

### Canva / Figma / Photoshop / Illustrator
- Canva: huge library, Pro adds brand fonts and uploads
- Figma: Google Fonts built-in; local fonts need the font agent
- Adobe: Adobe Fonts included with Creative Cloud

### Mobile apps
- Flutter: `google_fonts` package, `GoogleFonts.inter()`
- React Native: add font files to assets and set `fontFamily`
- iOS: SF Pro by default; Android: Roboto by default

---

## 15. Typography rules

| Rule | Recommendation |
|---|---|
| Body size (web) | 16px minimum; 18px for long reading |
| Body size (print) | 10 to 12pt |
| Line height | 1.4 to 1.6 body, 1.1 to 1.3 headings |
| Line length | 50 to 75 characters per line |
| Heading scale | 1.25 (major third) or 1.333 (perfect fourth) ratio |
| Contrast | At least 4.5:1 for body text (WCAG AA) |
| Paragraph spacing | About 0.75 to 1em |
| Alignment | Left-align body; avoid justified on narrow screens |
| ALL CAPS | Add letter-spacing 0.05 to 0.1em; use rarely |
| Bold | For emphasis only; do not bold whole paragraphs |
| Italic | Use real italics, not slanted fakes |
| Numbers | Tabular numbers for tables: `font-variant-numeric: tabular-nums` |
| Quotes and dashes | Use curly quotes and proper em/en dashes |
| Font count | 2 families, 3 at most |
| Weights | 400 for body, 500 to 700 for emphasis |

---

## 16. Hindi + English mixed text

- Put the English (Latin) font first and the Devanagari font next: `font-family: "Inter", "Noto Sans Devanagari", sans-serif;`
- Families that cover both scripts well: **Poppins, Noto Sans, Hind, Mukta, Baloo 2, Noto Serif**
- Hindi usually needs larger line-height (1.6 to 1.8) than English
- In Word, set **Latin text font** and **Complex scripts font** separately
- See the companion file `devanagari-fonts-skill.md` for the full Devanagari list

---

## 17. Licensing

| Source | License | Commercial use |
|---|---|---|
| Google Fonts | OFL / Apache 2.0 | Yes, free, can embed and self-host |
| Adobe Fonts | Adobe subscription | Yes, while subscribed |
| System fonts (Windows/macOS) | OS license | Limited; check before embedding in apps |
| Commercial foundries (Helvetica, Gotham, Proxima Nova) | Paid | Requires purchase |
| Dafont / random free sites | Varies | Often personal use only; always check |

Free-for-commercial-use safe bets: any font from Google Fonts, Font Squirrel (check each), Fontshare, Open Foundry.

---

## 18. Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| Wrong font showing | Name misspelled, font not loaded | Check quotes, spelling, network request |
| Falls back to Times | Font not installed or blocked | Add proper fallback stack, load via link |
| Flash of invisible text | Font still loading | `font-display: swap` |
| Flash of unstyled text | Fallback differs in metrics | Use `size-adjust` or a similar fallback |
| Blurry text | Font smoothing, low DPI | Use 16px+, `-webkit-font-smoothing: antialiased` |
| Bold looks fake | Weight not loaded | Load the real 700 weight |
| PDF has different font | Not embedded | Embed fonts, or use HTML to PDF |
| Matplotlib font missing | Not installed | `fc-list`, then add font to font path |
| Odd characters (e.g. squares) | Glyph not in font | Use Noto or add fallback |
| Layout shifts on load | Different font metrics | Preload and use fallback metrics |
| Font looks different on Mac vs Windows | Rendering engines differ | Normal; test on both |
| Ligatures unwanted | Code font ligatures | `font-variant-ligatures: none` |

Useful commands (Linux/macOS): `fc-list`, `fc-list | grep -i inter`, `fc-match "Inter"`.

---

## 19. Checklist

- [ ] Maximum 2 to 3 font families
- [ ] Fallback stack provided (ends in `sans-serif` / `serif` / `monospace`)
- [ ] Only the weights used are loaded
- [ ] `font-display: swap` set
- [ ] Body at least 16px (web) or 10pt (print)
- [ ] Line height 1.4 to 1.6
- [ ] Contrast checked (4.5:1)
- [ ] Heading hierarchy clear
- [ ] Fonts embedded in PDFs
- [ ] License checked for commercial use
- [ ] Tested on mobile and desktop
- [ ] Mixed-language text checked (Hindi + English if needed)
- [ ] Real bold/italic styles used, no fake styles

---

## 20. Instructions for Claude

1. Identify the medium first (web, PDF, Word, slides, design, app).
2. Pick fonts from the matching table in Sections 3 to 8 and the use-case table in Section 12.
3. Always provide a fallback stack (Section 10).
4. Use at most two font families unless asked otherwise; use Section 11 for pairings.
5. For PDFs prefer HTML to PDF (Chromium/WeasyPrint) so fonts and shaping render correctly.
6. If the network is off, do not try to download fonts. Check installed fonts with `fc-list` and use what exists, then say which font was not used.
7. For Hindi + English text, load Section 16 and the Devanagari skill file.
8. Before finishing, run the checklist in Section 19.
9. Never claim a font is available on a system without checking when output depends on it.
