---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/graphic-design/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/graphic-design/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:graphic-design:overview
kind: guide
module: graphic-design
section: graphic-design
title: Graphic Design - Landscape and Taxonomy
status: source-custody
source_custody: partial
current_path: graphic-design/00-OVERVIEW.md
canonical_path: graphic-design/00-OVERVIEW.md
backsource_ids: [proof-backfill:graphic-design:00-overview, git-history:graphic-design:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Graphic Design — Landscape and Taxonomy

## The Editor's Principle

> Design is the discipline of leaving out. The Editor removes until only what matters remains.

This volume collects four fields that appear unrelated until you see the shared
operation: reduction. A graphic designer eliminates visual noise until hierarchy
emerges. A comics artist eliminates drawn moments until the reader's imagination
fills the gap. A fashion editor eliminates garments from a collection until a
silhouette thesis crystallizes. A sports scientist eliminates wasted motion until
performance converges on signal.

The verb is always the same: *cut*.

```
THE EDITOR'S SPECTRUM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  VISUAL              NARRATIVE            MATERIAL             PHYSICAL
  REDUCTION           REDUCTION            REDUCTION            REDUCTION
  ┌───────────┐       ┌───────────┐        ┌───────────┐        ┌───────────┐
  │ GRAPHIC   │       │ COMICS &  │        │ FASHION   │        │ SPORTS    │
  │ DESIGN    │       │ SEQUENTIAL│        │           │        │ SCIENCE   │
  │           │       │ ART       │        │           │        │           │
  │ Remove    │       │ Remove    │        │ Remove    │        │ Remove    │
  │ visual    │       │ drawn     │        │ garments  │        │ wasted    │
  │ noise     │       │ moments   │        │ from the  │        │ motion    │
  │           │       │           │        │ collection│        │           │
  │ UNTIL:    │       │ UNTIL:    │        │ UNTIL:    │        │ UNTIL:    │
  │ Hierarchy │       │ Closure   │        │ Silhouette│        │ Signal    │
  │ emerges   │       │ activates │        │ thesis    │        │ dominates │
  │           │       │           │        │ holds     │        │ noise     │
  └─────┬─────┘       └─────┬─────┘        └─────┬─────┘        └─────┬─────┘
        │                   │                    │                    │
        v                   v                    v                    v
   White space          The gutter          The edit             Economy of
   does the work        does the work       does the work        movement
                                                                 does the work
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  What you leave out is the design.
```

### The Four Cuts

**Graphic Design — Visual Reduction.**
The grid is a constraint machine. Typography establishes hierarchy by making
most text subordinate so a few elements dominate. White space is not absence;
it is the structural force that separates signal from noise. Muller-Brockmann's
Swiss grid, Rand's single-mark logos, Vignelli's restrained palette — every
canonical move in the field is a subtraction. The designer's job is not to fill
the canvas. It is to empty it until only the message remains.

**Comics & Sequential Art — Narrative Reduction.**
McCloud's closure theory is the formal account: the reader's imagination does
more work than the artist's pen. The gutter between panels is where time,
motion, and causation happen — none of it drawn. A splash page earns its impact
by the panels that *were not* splash pages. Manga's aspect-to-aspect transitions
linger in a scene without advancing plot — editing the narrative to exclude
forward motion, forcing the reader to inhabit a moment. The best sequential
artists know that what they choose not to draw is the story.

**Fashion — Collection Editing.**
A runway show is 30-40 looks. A designer may sketch 300. The creative director's
role is editorial: cut until the collection has a thesis. Silhouette, proportion,
fabric — these are the signal. Everything else is noise. Haute couture exists as
the extreme case: each piece is so reduced in production volume (dozens per season)
that every stitch must earn its place. Fast fashion inverts the principle — it
adds everything, edits nothing, and drowns in volume. The quality gap between
tiers is not craftsmanship alone; it is editorial discipline.

**Sports Science — Performance Editing.**
An elite sprinter eliminates wasted lateral motion until every joule transfers
to forward velocity. A cyclist's power curve is a signal extraction problem: strip
away junk miles, accumulate load at specific thresholds, taper before competition.
Periodization is temporal editing — cut training phases that don't serve the peak.
The acute-to-chronic workload ratio is a noise filter: separate the injury-risk
signal from the background of daily load variation. The body is the medium; the
edit is in what training you *don't* do.

### The Engineering Bridge: Editing Code

Refactoring is editing. You do not add features when you refactor; you remove
until the structure clarifies. Dead code elimination, extracting a function,
collapsing a class hierarchy — each operation reduces surface area so the
remaining code carries more meaning per line.

```
THE EDITING OPERATION ACROSS DOMAINS
─────────────────────────────────────────────────────────────────────
  Domain          Raw material      The cut             What remains
─────────────────────────────────────────────────────────────────────
  Graphic design  Canvas + elements Remove clutter      Hierarchy
  Comics          Drawn moments     The gutter          Closure
  Fashion         Sketched looks    Collection edit     Silhouette thesis
  Sports science  Training volume   Periodization       Peak performance
  Software        Working code      Refactoring         Clean abstraction
─────────────────────────────────────────────────────────────────────
  Every domain:   Excess            Disciplined removal Signal
```

The compiler does it too. Dead code elimination, constant folding, inlining —
the optimizer's entire job is to remove instructions until only the necessary
computation remains. `gcc -O2` is The Editor applied to machine code.

A design system and a software architecture share the same quality metric:
how much can you remove before it breaks? The answer reveals how much was
structural and how much was noise. In both disciplines, the residue after
reduction is the design.

---

## The Big Picture

On the web, layout can arrange content in rows and columns independently of its source order. Keep the document order meaningful for readers who navigate it sequentially [@w3cGridLayout, §1].

```
+--------------------------------------------------------------------+
|                    GRAPHIC DESIGN FIELD MAP                        |
|                                                                    |
|  HISTORICAL MOVEMENTS          CORE DISCIPLINES                    |
|  --------------------          ----------------                    |
|  Arts and Crafts (1880s)       Typography                          |
|  Art Nouveau (1890-1910)       Grid and Layout                     |
|  Constructivism (1917-1930)    Color Theory                        |
|  Bauhaus (1919-1933)           Image / Illustration                |
|  Swiss/Intl Style (1950-1970)  Identity / Brand                    |
|  American Modernism (1940-70)  Print Production                    |
|  Post-modernism (1970-1990)    Digital / Screen                    |
|  Digital Era (1990-present)    UX / Interaction Design             |
|                                                                    |
|  INDUSTRY SECTORS              TOOLS (CONTEMPORARY)                |
|  ----------------              --------------------                |
|  Publishing / Editorial        Figma (UI, prototyping)             |
|  Advertising / Marketing       Adobe CC (Ps, Ai, Id)               |
|  Identity / Branding           Affinity Suite                      |
|  Packaging                     Sketch (macOS UI)                   |
|  Environmental / Wayfinding    Procreate (illustration)            |
|  Web / UI Design               Canva (accessible design)           |
|  Motion Graphics               After Effects, Cinema 4D            |
|  Type Design                   Glyphs, RoboFont, FontLab           |
+--------------------------------------------------------------------+
```

---

## The Discipline Stack

```
CONCEPT / STRATEGY
      |
      v
+-------------------------------------------+
|  VISUAL COMMUNICATION                     |
|                                           |
|  What message? To whom? How?              |
|  Audience, purpose, tone, medium          |
+-------------------------------------------+
      |
      v
+-------------------------------------------+
|  DESIGN SYSTEMS                           |
|                                           |
|  Typography   Color   Grid   Iconography  |
|  (the repeatable structure)               |
+-------------------------------------------+
      |
      v
+-------------------------------------------+
|  COMPOSITION / LAYOUT                     |
|                                           |
|  Hierarchy  Contrast  Rhythm  White space |
|  (how elements are arranged)              |
+-------------------------------------------+
      |
      v
+-------------------------------------------+
|  PRODUCTION / OUTPUT                      |
|                                           |
|  Print (CMYK, DPI, bleed, trim)           |
|  Screen (RGB, px, vector, raster)         |
|  Motion (fps, keyframes, easing)          |
+-------------------------------------------+
```

---

## Taxonomy: Movements and Their DNA

```
+------------------+--------+------------------+-----------------------------+
| MOVEMENT         | ERA    | ORIGIN           | CORE THESIS                 |
+------------------+--------+------------------+-----------------------------+
| Arts and Crafts  | 1880s  | Britain          | React vs industrial mass    |
|                  |        | (William Morris) | production; handcraft =     |
|                  |        |                  | truth and beauty            |
+------------------+--------+------------------+-----------------------------+
| Art Nouveau      | 1890-  | France/Belgium   | Nature as ornament; flowing |
|                  | 1910   |                  | organic curves; decorative  |
|                  |        |                  | unity of all arts           |
+------------------+--------+------------------+-----------------------------+
| Constructivism   | 1917-  | Soviet Union     | Art serves revolution;      |
|                  | 1930   | (Rodchenko,      | geometric abstraction;      |
|                  |        |  Lissitzky)      | typography as image         |
+------------------+--------+------------------+-----------------------------+
| De Stijl         | 1917-  | Netherlands      | Pure abstraction: grid,     |
|                  | 1931   | (Mondrian,       | primary colors, horizontal/ |
|                  |        |  van Doesburg)   | vertical only               |
+------------------+--------+------------------+-----------------------------+
| Bauhaus          | 1919-  | Germany          | Art + craft + industry;     |
|                  | 1933   | (Gropius,        | functional beauty; the      |
|                  |        |  Moholy-Nagy)    | school as living experiment |
+------------------+--------+------------------+-----------------------------+
| Swiss / Intl     | 1950-  | Switzerland      | Grid, Helvetica, objectivity|
|                  | 1970   | (Muller-Brockmann| photography over illustr.   |
|                  |        |  Ruder, Hofmann) | universal communication     |
+------------------+--------+------------------+-----------------------------+
| American Modern  | 1940-  | USA              | Corporate modernism; design |
|                  | 1970   | (Rand, Bass,     | as problem-solving; form    |
|                  |        |  Glaser)         | follows function with joy   |
+------------------+--------+------------------+-----------------------------+
| Post-Modern      | 1970-  | USA/Italy        | Rules are for breaking;     |
|                  | 1990   | (Emigre,Cranbrook| multiple layers, irony,     |
|                  |        |  Memphis group)  | historical pastiche         |
+------------------+--------+------------------+-----------------------------+
| Digital Era      | 1990-  | Global           | Screen as primary medium;   |
|                  | present| (Adobe, then web)| UX, interaction, systems    |
+------------------+--------+------------------+-----------------------------+
```

---

## The Functional Domains

### Print Design

```
+------------------------------------------+
|  PRINT DESIGN                            |
|                                          |
|  Editorial: books, magazines, newspapers |
|  Identity: logos, stationery, packaging  |
|  Advertising: posters, billboards        |
|  Signage: wayfinding, environmental      |
|                                          |
|  Technical realities:                    |
|  - CMYK color (not RGB)                  |
|  - DPI: 300 for print, 72 for screen     |
|  - Bleed: 3-5mm beyond trim edge         |
|  - Fonts embedded or outlined            |
|  - PDF/X-1a or PDF/X-4 for press         |
+------------------------------------------+
```

### Screen / Digital Design

```
+------------------------------------------+
|  SCREEN DESIGN                           |
|                                          |
|  Web: responsive layouts, HTML/CSS aware |
|  UI/App: components, states, interaction |
|  Social: fixed-format, thumb-stopping    |
|  Motion: animation, video, broadcast     |
|                                          |
|  Technical realities:                    |
|  - RGB / HEX / HSL color                 |
|  - px for raster, SVG for vector         |
|  - 72/96/144 ppi (Retina = 2x)           |
|  - Accessibility: WCAG 2.1 contrast      |
|  - Design tokens: bridge design to code  |
+------------------------------------------+
```

---

## Core Principles (Invariant Across Movements)

These principles hold regardless of aesthetic. Every movement re-interprets them,
not replaces them.

```
PRINCIPLE        DEFINITION
---------        ----------
Hierarchy        Visual weight signals importance. Reader's eye follows
                 the designed path: largest -> smallest, dark -> light.

Contrast         Difference creates emphasis. Type weight, size, color,
                 texture, positive/negative space.

Alignment        Elements relate to each other spatially. Invisible lines
                 create order. Misalignment signals noise, not intention.

Repetition       Consistent visual elements create cohesion across a system.
                 Repeat color, type, pattern -- not sameness but rhythm.

Proximity        Related elements group together. Unrelated items have
                 more space between them.

White Space      Not emptiness -- active structural element. Air around
(negative space) content lets it breathe and signals quality.

Gestalt          The whole exceeds its parts. Closure, continuation,
                 similarity, figure/ground -- the eye completes patterns.
```

---

## How Graphic Design Relates to Adjacent Fields

```
  GRAPHIC DESIGN <-> FINE ART
    Shared: visual language.

  GRAPHIC DESIGN expands into TYPOGRAPHY (in use), which informs
  TYPE DESIGN (making letterforms).
    Shared: grid, type.

  TYPOGRAPHY expands into UI/UX DESIGN, which evolves into
  PRODUCT DESIGN.
    Shared: interaction model.

  UI/UX DESIGN combines with MOTION DESIGN, which uses
  FILM / ANIMATION techniques.
    Shared: time + sequence.
```

---

## The Color Model Split: Print vs Screen

```
SUBTRACTIVE (PRINT)          ADDITIVE (SCREEN)
-------------------          -----------------
CMYK                         RGB / HEX / HSL

Cyan + Magenta               Red + Green + Blue
+ Yellow + Black             of light = white

All pigments combined        All light off = black
approach black (K = Key)

Pantone = spot colors        sRGB = web standard
(one ink, consistent)        Display P3 = wide gamut

Use when: physical ink       Use when: pixels on screens
```

---

## Cross-References

- [Bauhaus](01-BAUHAUS.md) starts the modern design-school lineage behind much of the field map.
- [Swiss Style](02-SWISS-STYLE.md) develops grid, typography, and objectivity into a mature visual system.
- [Contemporary Graphic Design](09-CONTEMPORARY.md) follows the landscape into current tools, platforms, and practice.

## Common Confusion Points

**"Design vs. Art"** -- Art is self-expression; graphic design is communication
with an audience and purpose. Design that nobody can read or act on has failed,
regardless of its beauty. This is the Bauhaus thesis made practical.

**"Raster vs. Vector"** -- Raster (JPG, PNG, PSD) is a grid of pixels; zoom in
and it degrades. Vector (SVG, AI, EPS) is mathematics (Bezier curves); infinitely
scalable. Logos must be vector. Photos are raster.

**"The grid is invisible but mandatory"** -- Every well-designed layout is built on
a grid system, even when the final piece looks asymmetric or free-form. The grid
is the constraint you design within, not the output.

**"Font vs. Typeface"** -- Helvetica is a typeface (the design). Helvetica Bold 12pt
is a font (a specific instance). The distinction matters in type design; in daily
use most people say font for both.

**"Modernism is not minimalism"** -- Swiss modernism is restrained but purposeful.
Minimalism (as an aesthetic movement) came later and is often decorative restraint.
The Bauhaus was modernist but very much included color, craft, and playfulness.

---

## Decision Cheat Sheet

| Situation | Approach | Why |
|-----------|----------|-----|
| Information clarity under space constraints | Swiss grid system (modular grid + single typeface) | Constraint-driven layout maximizes legibility and consistency |
| Brand identity needing confident singular vision | American-modernist single-solution approach (Rand model) | One definitive mark, presented with conviction; scales across all touchpoints |
| Multi-language or international audience | Swiss style (Akzidenz-Grotesk/Helvetica, asymmetric grid) | Neutral typography; visual hierarchy doesn't depend on reading the language |
| Expressive, cultural, or editorial design | Post-Swiss (Weingart, Carson, Brody) or historical reference | Break the grid when the content demands emotional response over clarity |
| Systematic corporate identity program | Standards manual approach (1960s tradition) | Define every application so consistency survives delegation to non-designers |
| Digital/interactive design system | Component-based design system (Atomic Design model) | Reusable components compose like software modules; consistency at scale |
| How type works in a design context | 05-TYPOGRAPHY-DESIGN.md  | Cross-reference |
| Color theory applied to brand | 06-COLOR-IN-DESIGN.md | Cross-reference |
| How brand identity systems work | 07-BRAND-IDENTITY.md | Cross-reference |
| How print design became web design | 08-DIGITAL-TRANSITION.md | Cross-reference |
| What designers actually do today | 09-CONTEMPORARY.md | Cross-reference |
