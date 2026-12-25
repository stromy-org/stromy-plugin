# STROMY — Brand Guidelines

**Intelligence, Orchestrated.**

> **⚠️ v4.0 "Velvet Score" (June 2026).** Foundation (§1), Logo (§2), Colour (§3), Type (§4),
> Motif (§5) and Iconography (§7) are the **new** system. The imagery **library** (§6) is built in
> the imagery phase (Pillar 5) — the *direction* there is locked. The S-curve symbol is **retired**;
> the mark is the **dot-dome** (orchestra seating, one indigo focal dot). `charter.json` is the
> source of truth.

---

## 1. Brand Foundation

### Brand Essence
STROMY transforms complex workflows into orchestrated intelligence.

### Positioning
For corporates and consulting agencies drowning in unstructured processes, STROMY is the AI orchestration partner that designs and builds analytical workflows — from media research to crisis management to strategy audits — delivering the structured, trust-grade outputs their stakeholders expect. Unlike generic AI consultancies, Stromy brings the maestro's precision: every workflow is composed, every output is publication-ready.

### Name Origin
Stromy is a syllable swap of *maestro* — the orchestra conductor. The name encodes the brand's core promise: orchestrating complex systems into coherent, authoritative output.

### Archetype
- **Primary:** Sage — knowledge authority, editorial restraint, evidence-first
- **Secondary:** Magician — transformative, complex-to-simple, visionary but grounded

### Brand Personality

| Trait | Spectrum | Expression |
|-------|----------|------------|
| **Authoritative** | Formal ◆◆◆◆○ Casual | Speaks with earned confidence, never arrogance |
| **Precise** | Analytical ◆◆◆◆○ Intuitive | Data-led, evidence-first, structured outputs |
| **Transformative** | Traditional ○○◆◆◆ Innovative | Takes the complex and makes it actionable |
| **Restrained** | Reserved ◆◆◆○○ Expressive | Lets the work speak; no flash without substance |
| **Grounded** | Established ◆◆◆○○ Rebellious | Trusted partner energy, not disruptor posturing |

### Voice
Write like a senior partner who has already done the work and is now giving the clearest answer. Lead with the insight, not the method.

Do:
- Lead with the conclusion, not the process
- Keep sentences controlled and direct — short, declarative, no hedging
- Make technical ideas legible to C-suite and analysts alike
- Use specific nouns and verbs; data and evidence always present
- Aim for Economist tone: confident, slightly wry, never breathless

Do not:
- Perform futurism or use startup hype ("revolutionary", "game-changing", "disruptive")
- Over-romanticize AI or explain AI basics — assume an informed reader
- Use vague transformation language or filler ("in today's rapidly changing landscape...")
- Sound like startup marketing or use passive voice when active is available
- Use exclamation marks in professional contexts

---

## 2. Logo System

### The Dot-Dome
STROMY's mark is the **dot-dome**: a polar lattice of dots forming an orchestra dome (the seating curve of an ensemble), with a single **indigo focal dot** at the podium on the central axis. It renders orchestration literally — many individual parts arranged into one coherent, rising form — without depicting an instrument. The S-curve symbol and orchestration-node wordmark of the prior identity are **retired**.

### Wordmark
`STROMY` is set in **Space Grotesk 600** with open tracking (~0.14em) — a contemporary geometric sans, deliberately not a serif. On covers and heroes the wordmark rises from the dot-dome (dome below, wordmark above) as a single composition.

### Construction Rules
- Dots are true circles; the dome is a 6-row polar lattice, dots scaling slightly larger toward the base.
- Exactly **one** indigo (`#61009E`) focal dot — at the podium, on the central axis.
- All other dots are cream (`#F4F1EA`) on dark grounds or ink (`#16161A`) on light grounds.
- The wordmark uses Space Grotesk 600; never substitute another face in production.

### Core Lockups
- **Primary** (`logo.svg`) — dot-dome + Space Grotesk wordmark for light backgrounds
- **White** (`logo_white.svg`) — primary lockup for dark backgrounds (cream dots)
- **With tagline** (`logo_tagline.svg`) — wordmark + "Intelligence, Orchestrated."
- **Mono** (`logo_mono.svg`) — single-colour `currentColor` version for emboss, watermark, constrained use
- **Mark** (`symbol.svg`) — dot-dome only, cream dots (dark grounds)
- **Mark light** (`symbol_light.svg`) — dot-dome only, ink dots (light grounds)
- **Mark mono** (`symbol_mono.svg`) — single-colour dome
- **Living-mark variants** (`symbol_apex.svg`, `symbol_center.svg`) — the focal dot relocated to the dome apex / centre, for motion frames and expressive placements; **the podium (base-axis) dome is the canonical mark**
- **Secondary "scored" lockup** (`secondary.svg`, `secondary_white.svg`) — the deliberately misaligned STROMY wordmark for cover slides, home-page heroes, section openers
- **Favicon** (`favicon.svg`) — simplified dome optimised for 16px rendering

### When to Use Which
- **Primary lockup**: headers, hero sections, report covers, presentation title slides, business cards
- **Secondary "scored" lockup**: cover slides, home-page hero, section openers — where the brand can be expressive
- **Mark alone**: favicons, app icons, social avatars, watermarks, footers — where the name is established or space is constrained
- **Living-mark variants (apex/center)**: motion entrances and editorial placements only — never for primary identification

### Clear Space
Minimum clear space equals the height of one dome row on all sides.

### Minimum Size
- Full lockup: do not render below 120px wide
- With tagline lockup: do not render below 180px wide
- Mark alone: minimum 24px; use the favicon variant below 24px
- Favicon variant: optimised for 16px, works down to 12px

### Logo Do Nots
- Do not stretch, skew, or rotate the mark
- Do not add a second focal dot — the signal is singular
- Do not recolour the focal dot away from indigo, or the field dots away from cream/ink
- Do not set the wordmark in a serif or any face other than Space Grotesk
- Do not place the mark over busy images without a calm backing
- Do not reintroduce the retired S-curve or orchestration-node mark

---

## 3. Color System

### Primary Palette
| Name | Hex | Role |
|------|-----|------|
| Concert Black | `#0B0B0C` | Primary dark ground |
| Dark Amethyst | `#31004F` | Brand colour, headers, structure |
| Indigo | `#61009E` | Signal accent, highlights, the dome's focal dot |
| Cream | `#F4F1EA` | Report paper, light UI surfaces (`--content-surface-light`; the older `--stromy-neutral-50` still holds `#F4EFE6` until the brand's switch) |
| White | `#FFFFFF` | High-contrast light surface |

### Supporting
| Name | Hex | Role |
|------|-----|------|
| Deep Forest | `#1E462F` | Secondary colour, success states |
| Mauve | `#9B7BB8` | Light secondary accent |
| Thistle | `#E5D2FA` | Light tint surface, callout panels |

### Neutrals
| Name | Hex | Role |
|------|-----|------|
| Ink | `#16161A` | Primary text on light |
| Slate | `#6E6A75` | Secondary text |
| Ash | `#8C8792` | Metadata and tertiary text |
| Mist | `#C9C9D0` | Hairlines, disabled |

### Usage Rules
- **Indigo is a signal, not a flood colour** (≈10% of any composition).
- **Cream / White** are the light surfaces; **Concert Black** (`#0B0B0C`, not pure `#000`) is the dark ground.
- **Dark Amethyst carries the brand weight.**
- **Deep Forest** is the sparing secondary (and `success`); functional **ochre** (`#B8860B`) and **wine** (`#8E2F4F`) cover warning / error in RAG contexts only.
- Use colour in a **60 / 30 / 10** balance: 60% black/cream neutral · 30% amethyst structure · 10% indigo signal.

---

## 4. Typography

### Type Stack
| Role | Family | Usage |
|------|--------|-------|
| Wordmark / Label | Space Grotesk | Logo wordmark, UI labels, overlines, navigation |
| Display | Fraunces | Editorial headlines, cover titles, pull quotes |
| Body | Plus Jakarta Sans | Interface copy, body text, navigation |
| Data | IBM Plex Mono | Metadata, captions, system labels, tables, chart notes |

### Type Scale
| Name | Size | Weight | Line Height |
|------|------|--------|-------------|
| Display XL | 48px | 500 | 1.05 |
| Display LG | 36px | 500 | 1.05 |
| Display MD | 24px | 500 | 1.12 |
| Display SM | 20px | 500 | 1.2 |
| Heading | 18px | 600 | 1.3 |
| Body | 15px | 400 | 1.7 |
| Body Small | 13px | 400 | 1.6 |
| Overline | 11px | 500 | 1.4 |
| Mono | 12px | 400 | 1.45 |

### Typography Principles
- Space Grotesk is the wordmark + UI/label voice — precise, contemporary, set tight
- Fraunces should feel authored and calm, not ornamental — editorial headlines only
- Plus Jakarta Sans carries most dense reading and UI work
- IBM Plex Mono should be used as a precision layer, not as decoration

---

## 5. Motif Family — the Velvet Score dot family

STROMY uses a **three-part dot family**, all descended from the dot-dome. Abstract dots only — **no literal staves, clefs, or noteheads.** Each motif is assigned by role, never sprinkled for taste.

### 1. Dot-dome
Role: **identity** (also the logo mark)

The polar dome itself, reused as a signature flourish at small scale — closing slides, footers, watermarks. Carries the one indigo focal dot. Drives the **dome-assemble** motion ("the orchestra composes itself" — the focal lands at the podium and settles, no bounce).

### 2. Dot-field — `motif-dot-field.svg` / `motif-dot-field-light.svg`
Role: **texture**

Concentric rings of dots radiating from a single indigo focal. Use full-bleed and faint (opacity 0.10–0.30) as hero/divider background texture, or small and crisp as a corner mark — the focal dot must stay perceptible. Drives the **field-breathe** motion (the field pulses; the focal pulses at centre).

### 3. Barline — `motif-barline.svg` / `motif-barline-light.svg`
Role: **rhythm / structure**

Abstract vertical barlines dividing horizontal space, with beat-dots on the baseline and one indigo accent beat. Use for footers, rails, and content-grid registration. Drives the **barline-reveal** motion (measures reveal left-to-right; the accent beat keys last).

### Family Rules
- Dots are true circles; barlines orthogonal with round linecaps.
- Exactly **one** indigo focal/accent dot per composition.
- Field dots are cream (`#F4F1EA`) on dark, ink (`#16161A`) on light.
- Assign by role — dome = identity, field = texture, barline = rhythm. Do not mix all three as decoration in one composition.
- **No literal musical notation** — orchestration is rendered through abstract dots.
- The stage-light radial (`--gradient-hero-stage`) is permitted **only** on hero surfaces; content/document backgrounds stay flat.

> *Superseded June 2026:* the prior Tempo Ledger / Data Rail / Switch Track / Echo Band family and the `pattern-tile` / `divider-*` SVGs are retired with the S-curve identity.

---

## 6. Imagery Direction

> The imagery **library** is built in the imagery phase (Pillar 5); the *direction* below is locked.

### Photography World
- the orchestra and the concert hall — strings, brass, woodwind, hands on instruments, the conductor, the hall and its architecture
- architectural and materially raw where it reinforces "system / structure"
- no generic stock office scenes; no synthetic "AI futurism" imagery

### Preferred Subjects
- instruments and players in tight, intimate crops (a bow on strings, a row of cellos, hands at a keyboard)
- the hall: seating curves, ceilings, stage light, structural geometry
- the dot-dome echoed in real ensembles seen from above

### Treatment
- desaturated, high-contrast, editorial
- tight crops over scenic views
- subtle indigo-toned overlay (opacity ~0.62) for cohesion on dark grounds

---

## 7. Iconography

### Style
- stroke-led
- clean terminals, round caps (matches the dot family)
- geometric but not playful; dot terminals where natural
- 24 × 24 grid
- Ink (`#16161A`) on light, Cream (`#F4F1EA`) on dark; indigo only as the single accent

### Usage
Icons should support information hierarchy, not become decorative stickers.

---

## 8. Brand Applications

### Reports
- Warm Paper background
- Fraunces titles
- IBM Plex Mono metadata
- Tempo Ledger for headers and major section structure
- Data Rail for evidence-heavy side panels and scorecards

### Presentations
- title and divider slides can use Tempo Ledger or Echo Band
- workflow slides can use Switch Track
- dashboard and analytical slides should prefer Data Rail accents
- never force one motif across the whole deck

### Website
- orchestration node wordmark in header and hero
- Tempo Ledger for major section structure
- Switch Track in process storytelling
- Echo Band for section transitions
- Data Rail in insight panels, timelines, or metrics

### Product / Workspace UI
- S-Curve symbol for app identity
- Data Rail for side navigation or state markers
- Switch Track for workflow or pipeline explanations

---

## 9. File Naming

### Logos (`logos/`)
- `logo.svg` — primary orchestration node wordmark (light background)
- `logo_white.svg` — orchestration node wordmark (dark background)
- `logo_tagline.svg` — wordmark + tagline lockup
- `logo_mono.svg` — monochrome wordmark (`currentColor`)
- `icon_dark.svg` — S-Curve symbol on obsidian background
- `icon_green.svg` — S-Curve symbol on forest background
- `icon_paper.svg` — S-Curve symbol on paper background
- `symbol.svg` — S-Curve symbol, no background (`currentColor`)
- `favicon.svg` — simplified 16px-optimized S-Curve variant

### Motifs (`assets/svg/`)
- `motif-dot-field.svg` / `motif-dot-field-light.svg` — concentric dot-field texture (ink / cream)
- `motif-barline.svg` / `motif-barline-light.svg` — barline measure rhythm (ink / cream)
- *(the dot-dome itself lives in `logos/symbol*.svg`)*

---

*STROMY — Intelligence, Orchestrated.*
*Version 4.0 — Velvet Score · June 2026 · imagery library (§6) pending Pillar 5*
