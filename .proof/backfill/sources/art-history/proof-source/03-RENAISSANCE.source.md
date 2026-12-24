---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 03-RENAISSANCE.md or promote .proof/backfill/sources/art-history/proof-source/03-RENAISSANCE.source.md after review"
proof_original: "03-RENAISSANCE.md"
proof_repair_command: "proof backfill 03-RENAISSANCE.md --output-source .proof/backfill/sources/art-history/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:art-history:renaissance
kind: guide
module: art-history
section: art-history
title: 03 - The Renaissance
status: source-custody
source_custody: partial
current_path: art-history/03-RENAISSANCE.md
canonical_path: art-history/03-RENAISSANCE.md
backsource_ids: [proof-backfill:art-history:03-renaissance, git-history:art-history:03-renaissance]
concepts: [renaissance]
root_concepts: [renaissance]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 03 — The Renaissance

## The Big Picture

```
RENAISSANCE ART: GEOGRAPHY AND CHRONOLOGY
============================================

  ┌────────────────────────────────────────────────────────────────────┐
  │                    ITALIAN RENAISSANCE                             │
  │                                                                    │
  │  PROTO-RENAISSANCE (Trecento, 14th c.)                             │
  │    Giotto di Bondone: pictorial space, psychological presence      │
  │    Duccio: Byzantine convention + incipient naturalism             │
  │                                                                    │
  │  EARLY RENAISSANCE / QUATTROCENTO (c. 1400–1490)                   │
  │    Florence: Brunelleschi, Masaccio, Donatello, Ghiberti           │
  │    Linear perspective codified c. 1413–1435                        │
  │    Medici patronage structures painting program                    │
  │                                                                    │
  │  HIGH RENAISSANCE (c. 1490–1527)                                   │
  │    Leonardo, Michelangelo, Raphael                                 │
  │    Papal Rome replaces Florence as center                          │
  │    Sack of Rome 1527 ends the moment                               │
  │                                                                    │
  │  VENETIAN RENAISSANCE (parallel, c. 1430–1580)                     │
  │    Bellini, Giorgione, Titian, Tintoretto, Veronese                │
  │    Color as structure (vs Florentine disegno)                      │
  │                                                                    │
  │  MANNERISM (c. 1520–1600)                                          │
  │    Post-High-Renaissance: Pontormo, Bronzino, Parmigianino         │
  │    Elongation, difficult poses, acid color, sophisticated wit      │
  └────────────────────────────────────────────────────────────────────┘

  ┌────────────────────────────────────────────────────────────────────┐
  │                   NORTHERN RENAISSANCE                             │
  │                                                                    │
  │  Flemish (c. 1420–1520): Van Eyck, Rogier van der Weyden,          │
  │    Hugo van der Goes, Hieronymus Bosch                             │
  │    Oil technique as fundamental innovation                         │
  │                                                                    │
  │  German (c. 1490–1550): Dürer, Grünewald, Cranach, Holbein         │
  │    Print culture + Reformation + portraiture                       │
  │                                                                    │
  │  French (c. 1494–): Italian influence after French invasion        │
  │    Fontainebleau School                                            │
  └────────────────────────────────────────────────────────────────────┘
```

---

## Linear Perspective: The Technical Breakthrough

In Masaccio's *Trinity*, painted architecture creates the impression of recession behind the wall. Trace the receding edges to see how the vanishing point organizes the fictive space [@ngaMasaccioTrinity].

### Brunelleschi's Demonstration Panel (~1413)

Filippo Brunelleschi (architect, Florence) demonstrated linear perspective with an
experiment that is now legendary but was precisely engineered:

```
BRUNELLESCHI'S EXPERIMENT
===========================

  Step 1: Paint the Baptistery of San Giovanni on a panel,
          viewed from a fixed hole in the Cathedral portal.

  Step 2: Drill a small hole through the panel at the
          exact vanishing point (horizon level).

  Step 3: Viewer holds the panel, back side toward their face,
          looks through the hole at a MIRROR held at arm's length.

  Step 4: The mirror reflects the painted panel back.
          At the correct distance, the painted image aligns
          perfectly with the real Baptistery visible over
          the mirror's edge.

  WHAT THIS PROVES:
  - The perspective construction correctly predicts how
    the real building looks from that exact viewpoint
  - Mathematical projection maps 3D onto 2D with precision
  - Architecture (Brunelleschi's domain) and painting
    share the same geometric substrate

  WHAT IT IS NOT:
  - It is not "how the eye sees" (the eye sees binocularly,
    with a spherical retina, moving constantly)
  - It is a convention that produces the ILLUSION of how
    a monocular eye sees from a fixed point
  - It is geometrically coherent, not physiologically exact
```

### Alberti's Della Pittura (1435): Codification

Leon Battista Alberti translated Brunelleschi's empirical demonstration into
a theoretical framework for painters:

```
ALBERTI'S CONSTRUCTION METHOD
================================

  PICTURE PLANE: The painting is a transparent window
  (finestra aperta = open window) through which the viewer
  sees the depicted scene.

  VANISHING POINT: One point on the horizon where all
  orthogonals (recession lines) converge.

  HORIZON LINE: At the viewer's eye level.

  CONSTRUCTION:
  ┌──────────────────────────────────────────────────────────────┐
  │ 1. Establish ground line (bottom of picture plane)           │
  │ 2. Divide into braccia (units of measure)                    │
  │ 3. Choose horizon height (= viewer's eye level)              │
  │ 4. Place vanishing point on horizon                          │
  │ 5. Draw orthogonals from vanishing point to ground divisions │
  │ 6. Set transversals (horizontal lines) using separate        │
  │    diagonal construction to correctly foreshorten            │
  │    the receding floor tiles                                  │
  └──────────────────────────────────────────────────────────────┘

  KEY INSIGHT: Any horizontal line parallel to the picture plane
  remains horizontal. Any line perpendicular to it converges
  at the vanishing point. Lines at any angle between these
  converge at different points on the horizon (distance points).

  ALBERTI'S ADDITIONS:
  - istoria (narrative) as the highest goal of painting
  - compositional theory: variety of figures, ages, emotions
  - the painter must know geometry, math, history
```

### One-Point vs Multi-Point Perspective

```
PERSPECTIVE SYSTEMS
=====================

  ONE-POINT (central) perspective:
    Single vanishing point on horizon
    Works when you face a surface head-on
    Creates symmetrical, frontal compositions
    Raphael's School of Athens: one VP dead center

  TWO-POINT perspective:
    Two VPs on horizon (one to each side)
    Works when you see a corner of a building
    More naturalistic for architectural views
    Used increasingly from 16th c. onward

  THREE-POINT perspective:
    Three VPs (two on horizon + one above or below)
    Buildings seen from above or below
    Not commonly used in Renaissance; appears later

  ATMOSPHERIC PERSPECTIVE (Leonardo's addition):
    Objects at distance: less sharp, less saturated,
    more blue-grey (atmosphere scatters light)
    Works in ADDITION to linear perspective
    Creates convincing deep landscape without vanishing point
```

---

## Florentine Quattrocento

### Masaccio (1401–1428): Space and Weight

Masaccio is the pivot figure — first painter after Giotto to apply linear perspective
and anatomical weight consistently:

- **Trinity fresco, Santa Maria Novella (c. 1427–1428)**: barrel-vaulted chapel in
  correct Brunelleschian perspective, figures with genuine bodily mass, skeleton below
  reading "What you are now I once was; what I am now you will be" — death and
  resurrection in one spatial system
- **Brancacci Chapel, Tribute Money (c. 1424–1427)**: three moments of one narrative
  in a single landscape (simultaneous narrative used naturalistically); Peter's feet
  have purchase on actual ground; faces are individuals, not types
- **Expulsion of Adam and Eve**: psychological anguish — Adam covers his face in
  shame, Eve looks up screaming — the first genuinely emotionally specific figures
  in post-classical Western painting

Masaccio dies at 27. What he might have accomplished is one of art history's
counterfactuals.

### Donatello (c. 1386–1466): Sculpture's Range

Donatello's career spans from proto-Renaissance classicism to almost expressionist
intensity:

- **Bronze David (c. 1440–1460s, possibly)**: first free-standing nude bronze since
  antiquity; adolescent, contrapposto, Goliath's head under his foot — David is
  small, almost preening; the victory is uncanny, not heroic
- **Mary Magdalene (c. 1453–1455)**: polychrome wood, emaciated penitent — the
  opposite of classical beauty; psychological devastation made visible; centuries
  ahead in expressive technique
- **Gattamelata equestrian bronze (c. 1445–1450, Padua)**: first large-scale
  equestrian bronze since Marcus Aurelius (Roman period); the general is a specific
  individual, not a type; reestablishes the ancient form for European sculpture

### Ghiberti's Baptistery Doors: Gates of Paradise

Lorenzo Ghiberti's East Doors of the Baptistery (1425–1452), named "Gates of Paradise"
by Michelangelo:

- Ten narrative Old Testament reliefs in gilt bronze
- Perspective recession built into the bronze: foreground figures high relief,
  background figures low relief, distant landscape in incised lines
- The panels combine multiple narrative moments in continuous landscape
  (the same compositional logic as Trajan's Column but now in one-point perspective)
- Jacob and Esau panel: a tour de force — architecture in correct perspective,
  five separate narrative moments, figures at six different scales matching their
  spatial position

---

## High Renaissance

### Leonardo da Vinci (1452–1519)

Leonardo is not primarily a painter (less than 20 paintings survive); he is the
extreme case of Renaissance *uomo universale* (universal man):

```
LEONARDO'S TECHNICAL INNOVATIONS
====================================

  SFUMATO (from Italian fumo = smoke):
  ┌───────────────────────────────────────────────────────────┐
  │ Outlines dissolved into gradual tonal transitions         │
  │ No hard contour lines at the edge of forms                │
  │ Layers of translucent oil glaze applied with fingers      │
  │ (fingerprints visible under microscopy in Mona Lisa)      │
  │ Form emerges from shadow rather than being bounded        │
  │ by line                                                   │
  │ Effect: figures exist in space rather than being placed   │
  │ against a background                                      │
  └───────────────────────────────────────────────────────────┘

  ATMOSPHERIC PERSPECTIVE (aerial perspective):
  ┌───────────────────────────────────────────────────────────┐
  │ Objects at distance: cooler, bluer, less saturated,       │
  │ less sharp, lighter in value (atmosphere between          │
  │ object and viewer scatters blue light)                    │
  │ Mona Lisa background: mountains dissolve into blue-grey   │
  │ haze -- the horizon is the farthest thing he can paint    │
  └───────────────────────────────────────────────────────────┘

  CARTOON TECHNIQUE:
  ┌───────────────────────────────────────────────────────────┐
  │ Full-scale preparatory drawing (cartoon = cartone = large │
  │ paper)                                                    │
  │ Pounced (perforated along lines and charcoal dust blown   │
  │ through) onto prepared surface to transfer composition    │
  │ OR incised through with stylus                            │
  │ The Virgin of the Rocks cartoon (Burlington House):       │
  │ full-scale, extraordinarily finished drawing, used as     │
  │ study not transfer (it is now an independent masterwork)  │
  └───────────────────────────────────────────────────────────┘

  CHIAROSCURO (Leonardo's development):
    Modeling form through strong tonal contrast
    Shadow is not just less light -- it has color
    The Last Supper (Milan, 1495-1498): SECCO not buon fresco
    (Leonardo wanted to rework it, secco allowed revision)
    Result: began deteriorating within decades of completion
```

### Michelangelo (1475–1564)

Michelangelo's career spans 70 years across sculpture, fresco, architecture, and poetry:

```
SISTINE CHAPEL CEILING (1508–1512)
=====================================

  LOGISTICS:
  - ~500 sq meters of ceiling
  - Scaffolding built (not lying on back -- standing looking up)
  - Worked in sections (giornate): face = one day
  - Assistants ground pigments, applied arriccio plaster
  - Michelangelo painted the final intonaco himself (mostly)
  - Changed the program as he proceeded: figures get larger
    toward the altar end (gaining confidence with scale)

  PROGRAM (center panels, reading from entrance to altar):
  Separation of Light from Dark
  Creation of Sun, Moon, Planets
  Separation of Land from Water
  Creation of Adam
  Creation of Eve
  Fall and Expulsion
  Sacrifice of Noah
  The Flood
  Drunkenness of Noah

  IGNUDI: idealized male nudes flanking the central scenes
    - No narrative function -- formal element
    - Display of contrapposto at extreme scale (each ~2m)
    - The nude male body as aesthetic/spiritual ideal

  SIBYLS and PROPHETS: flanking the central narrative
    - Alternating classical (pagan) sibyls and Hebrew prophets
    - All depicted as massively physical intellects
    - The Delphic Sibyl: turning, about to speak
    - Jeremiah: the artist's self-portrait (brooding)
```

Key sculptural concepts:

- **Non finito (unfinished)**: the Rondanini Pieta (worked on until days before death)
  and the Prisoners/Slaves show figures emerging from the block, not yet released.
  Michelangelo's stated view: the figure is already in the block; the sculptor
  removes what is not it. Whether this is biography or rhetoric, the partial figures
  are among his most powerful works.
- **Contrapposto heroics**: the David (1501–1504, 5.17m) — moment before battle;
  David turns his head right, sling over shoulder, the tension of a body about to
  act; heroic scale and psychological concentration.

### Raphael (1483–1520)

Raphael is the synthesizer — he absorbs Leonardo's sfumato, Michelangelo's
monumentality, and produces the definitive statement of High Renaissance harmony:

- **School of Athens (1509–1511, Vatican Stanza della Segnatura)**: the Platonic
  and Aristotelian philosophical traditions depicted in a barrel-vaulted space that
  echoes Bramante's architecture; Plato (Leonardo's face) pointing up, Aristotle
  pointing at the earth; every Greek philosopher present; Raphael includes himself
  in the lower right; the composition in perfect triangular balance

- **Compositional logic**: Raphael's Madonnas (Madonna of the Meadow, Sistine Madonna)
  use the pyramidal composition — figures organized into interlocking triangles,
  creating stable unity from complex arrangements

- **Rooms (Stanze)**: four Vatican apartments painted by Raphael and workshop;
  the *Fire in the Borgo*, *Liberation of St. Peter* — expanding pictorial
  possibilities of narrative

---

## Northern Renaissance

### Van Eyck's Oil Technique: The Technical Innovation

Jan van Eyck (c. 1390–1441) did not "invent" oil painting — oil binders existed
earlier — but he developed a system of oil glazing that enabled unprecedented effects:

```
VAN EYCK'S GLAZING SYSTEM
============================

  TRADITIONAL TEMPERA:            VAN EYCK OIL:
  ┌──────────────────────┐        ┌───────────────────────────────┐
  │ Fast drying (min.)   │        │ Slow drying (hours–days)      │
  │ Opaque               │        │ Transparent glazes possible   │
  │ Hatching to model    │        │ Layer over layer, each drying │
  │ No blending          │        │ Infinite blending while wet   │
  │ Surface is matte     │        │ Final surface luminous        │
  │                      │        │ Light penetrates layers,      │
  │                      │        │ reflects off white gesso base,│
  │                      │        │ passes back through glazes:   │
  │                      │        │ inner light effect            │
  └──────────────────────┘        └───────────────────────────────┘

  VAN EYCK'S GHENT ALTARPIECE (1432):
  - Surface texture of materials: fur, brocade, jewels, skin
  - Each material depicted at its own precise optical quality
  - Jan's self-portrait in the convex mirror (Arnolfini Portrait):
    both backs visible in the convex mirror, plus two witnesses --
    Van Eyck's claim to be the most observant painter alive
  - JOHANNES DE EYCK FUIT HIC (Jan van Eyck was here) --
    witness statement, not signature as we understand it

  OIL PROPERTIES:
  - Linseed oil: slow-drying, yellows with age
  - Walnut oil: slower-drying, less yellowing (used for blues)
  - Poppy oil: very slow-drying, least yellowing
  - DRIERS added: lead white accelerates drying in mixture
  - Glazes: pigment + medium without white = transparent
  - Scumbles: diluted opaque layer dragged over dried under-layer
```

### Dürer (1471–1528): Print Culture

Albrecht Dürer is the first major artist to recognize that prints could be primary
artworks, not just reproductions:

- **Woodcut**: ink-relief printing from carved wood block; Dürer pushes tonal range
  and complexity far beyond any predecessor; the Apocalypse series (1498) made him
  famous across Europe before he was 30
- **Engraving**: incised metal plate, ink wiped from surface into grooves, printed
  under pressure; allows finer lines than woodcut; Melencolia I (1514),
  Knight, Death and the Devil (1513) — philosophical programs in print form
- **Self-portraits**: radical self-promotion; Dürer at 26 in the frontal pose
  traditionally reserved for Christ; Dürer at 28 in fur collar — aristocratic
  self-fashioning; the first artist to systematically use self-portraiture as
  a career-long project

Print enables: wide distribution, multiple copies, crossing of geographic and
institutional boundaries, direct artist-to-collector market bypassing the guild system.

### Holbein (1497–1543): Portrait as Psychological Record

Hans Holbein the Younger, at the Tudor court:

- Surface precision inherited from Flemish painting (Van Eyck lineage)
- Psychological distance: the face is depicted with complete objectivity — no
  interpretation, no sfumato softening
- The Ambassadors (1533): two French diplomats, instruments of power and knowledge
  (globes, lutes, astronomical instruments), memento mori (skull in anamorphic
  projection across the bottom of the canvas — correct only from one oblique angle)
- Portrait of Henry VIII: the iconic image of tyrannical power — frontal pose,
  enormous physical presence, small eyes — the king as fact to be reckoned with

Anamorphosis (the skull in The Ambassadors) requires the viewer to move — the image
only resolves from one impossible angle. It is a memento mori that you cannot see
directly; you must approach it sideways.

---

## Patronage Structure

```
RENAISSANCE PATRONAGE ARC
============================

  MEDIEVAL GUILD SYSTEM:
  ┌────────────────────────────────────────────────────────┐
  │ Artist = craftsman in guild (Wool Guild, Silk Guild)   │
  │ Commissions arranged by guild guilds                   │
  │ Workshop system: master + journeymen + apprentices     │
  │ Iconographic program set by patron/clergy              │
  │ Artist had limited input on subject or composition     │
  └────────────────────────────────────────────────────────┘
                              |
                              v
  MEDICI PATRONAGE (Florence, c. 1430–1492):
  ┌────────────────────────────────────────────────────────┐
  │ Cosimo de' Medici: de facto ruler through banking      │
  │ Art as political instrument: civic piety + prestige    │
  │ Platonic Academy: humanist intellectual circle         │
  │ Botticelli (Primavera, Birth of Venus) -- Neoplatonist │
  │   mythological programs for private Medici spaces      │
  │ Lorenzo "il Magnifico": Michelangelo trained in his    │
  │   sculpture garden -- informal but influential         │
  └────────────────────────────────────────────────────────┘
                              |
                              v
  PAPAL COURT (Rome, c. 1490–1527):
  ┌────────────────────────────────────────────────────────┐
  │ Julius II ("Warrior Pope"): St. Peter's rebuilding,    │
  │   Sistine ceiling, Vatican stanze -- art as power      │
  │ Leo X (Medici pope): Raphael workshop, extensive       │
  │   Vatican decoration program                           │
  │ The artist as intellectual peer to the patron:         │
  │   Michelangelo argues with Julius II; Raphael dines    │
  │   with cardinals -- social elevation of the artist     │
  └────────────────────────────────────────────────────────┘
                              |
                              v
  EMERGENCE OF AUTONOMOUS ART MARKET:
  ┌────────────────────────────────────────────────────────┐
  │ Prints bypass patronage: Dürer sells directly          │
  │ Vasari's Lives (1550, 1568): artists have biographies  │
  │   and personalities -- the artist as subject           │
  │ Artist academies (Accademia del Disegno, 1563):        │
  │   artists separate from craftsmen guilds               │
  └────────────────────────────────────────────────────────┘
```

---

**CS/geometry bridge — linear perspective as a projection pipeline:** Brunelleschi's 1420s demonstration and Alberti's formalization in *Della Pittura* (1435) are, in modern terms, a perspective projection algorithm — the same transform your GPU runs on every frame. The mathematical structure:

```
LINEAR PERSPECTIVE = PERSPECTIVE PROJECTION (homogeneous coordinates)

  3D world point (X, Y, Z)
        │
        │  camera model: pinhole (no lens distortion)
        ▼
  Image plane at distance d from eye
        │
        │  projection: x' = d·X/Z,  y' = d·Y/Z
        ▼
  2D image point (x', y')

  Alberti's "costruzione legittima":
    ground plane = world XZ plane
    picture plane = image plane
    vanishing point = principal point (where optical axis hits image plane)
    transversals = horizontal grid lines = lines of constant Z
    orthogonals = lines converging to VP = rays from eye through scene

  The "distance point" construction Alberti describes
  is geometrically equivalent to computing the foreshortening
  of the ground plane using the camera's field of view.
```

Alberti didn't have the matrix formalism, but the geometric construction is identical to what homogeneous coordinate transforms formalize in the 20th century. The Renaissance artist's Cartesian ground plane, single viewpoint, and defined horizon are exactly the parameters of a perspective camera matrix. When Dürer built physical "perspective machines" (grids, sighting devices), he was building analog rendering rigs. Brunelleschi's original demonstration used a painted panel with a hole — the viewer looked through the hole to a mirror, comparing the painting to the actual scene: a controlled A/B test of the projection accuracy.

## Disegno vs Colorito: The Central Debate

The Renaissance organized a major debate about the basis of painting:

```
FLORENTINE DISEGNO          VENETIAN COLORITO
==================================================

  Drawing as foundation       Color as foundation
  Line defines form           Color IS form

  Intellectual activity       Sensory activity
  (associated with mind)      (associated with body)

  Preliminary drawing         Drawing on canvas
  on paper                    with the brush directly

  Form precedes color         Color and form inseparable

  Michelangelo: drawing       Titian: the final work
  is the father of all arts   discovers itself in the
                              making -- color is thought

  Academic hierarchy:         Counter-argument:
  disegno = basis of          color modulates space and
  architecture,               atmosphere with greater
  sculpture, painting         truth than line

  Legacy: Royal Academy       Legacy: Impressionism,
  doctrine; drawing as        painterly tradition
  training foundation
```

---

## Decision Cheat Sheet

| Question | Key figure / concept |
|----------|----------------------|
| Who codified linear perspective theoretically? | Alberti (Della Pittura, 1435) |
| Who first demonstrated it empirically? | Brunelleschi (~1413) |
| Who pioneered sfumato and aerial perspective? | Leonardo da Vinci |
| Who defined the contrapposto heroic body? | Michelangelo (David, Sistine) |
| Who invented the classic triangular compositional synthesis? | Raphael |
| Who developed oil glazing technique? | Jan van Eyck (c. 1420s) |
| Who established prints as independent artworks? | Dürer |
| What debate structures Italian Renaissance? | Disegno (Florence) vs Colorito (Venice) |

---

## Common Confusion Points

**Brunelleschi's invention**: Brunelleschi was an architect, not a painter. He
invented the perspective system to think about architecture and space, not to make
pictures. The painters (Masaccio, Alberti) immediately adopted it for painting.

**Oil painting origin**: Van Eyck did not "invent" oil painting. Cennini's handbook
(c. 1400) mentions oil painting. What Van Eyck invented was the specific system of
thin, transparent oil glazes over a white gesso ground that produces the characteristic
luminous effect. "Van Eyck invented oil painting" is a simplification that obscures
the technical specifics.

**Michelangelo's Sistine ceiling**: He did not paint it lying on his back. The
scaffolding was an elaborate structure Michelangelo designed himself; he stood on it
with his head tilted back. The lying-down image comes from the Irving Stone novel
*The Agony and the Ecstasy* (1961), not from historical record.

**Raphael as synthesizer vs derivative**: Raphael's synthesis is itself a creative
achievement. His School of Athens is not just borrowing — it is the invention of
the compositional form of the "group intellectual portrait" that all subsequent
group portraits refer back to.

**The "Renaissance Man" concept**: The uomo universale (Alberti's term, exemplified
by Leonardo) was an ideal articulated in the 15th century — the man of universal
knowledge and capability. It was not a description of what everyone was; it was a
prescriptive ideal that very few individuals approximated.

**Mannerism**: Not decadence or incompetence. Mannerism is a knowing, sophisticated
style that takes the High Renaissance as its model and then deliberately complicates,
elongates, and destabilizes it — Parmigianino's Madonna with the Long Neck is
intentionally strange, not accidentally wrong. It is the Renaissance equivalent of
postmodernism: a self-conscious late style.

---

## Cross-References

| If you need... | Go to |
|---|---|
| Classical and medieval precedents before Renaissance naturalism | [Prehistoric & Ancient Art](01-PREHISTORIC-ANCIENT.md) |
| Byzantine continuity and icon conventions | [Byzantine & Medieval Art](02-BYZANTINE-MEDIEVAL.md) |
| Baroque responses to Renaissance balance | [Baroque & Rococo](04-BAROQUE-ROCOCO.md) |
| Pigment and glazing chemistry behind Renaissance surfaces | [Pigments](../pigments/00-OVERVIEW.md) |
| Architectural perspective and spatial systems | [Architecture History](../architecture-history/00-OVERVIEW.md) |

## See also

- [Verrocchio’s workshop and painting attribution](VERROCCHIOS-WORKSHOP-AND-PAINTING-ATTRIBUTION.md)

## Related works and painting traditions

- [Venetian color in Renaissance painting](VENETIAN-COLOR-IN-RENAISSANCE-PAINTING.md)

## Religious scenes in paint

- [A continuous story in Masaccio’s Tribute Money](A-CONTINUOUS-STORY-IN-MASACCIOS-TRIBUTE-MONEY.md) · How does a viewer follow one figure through three moments on the same wall?

## A sitter meets the viewer

- [Two friends in a Renaissance double portrait](TWO-FRIENDS-IN-A-RENAISSANCE-DOUBLE-PORTRAIT.md) · What can a shared book suggest about the relationship between two sitters that a costume cannot?
- [A mirror in a painter’s self-portrait](A-MIRROR-IN-A-PAINTERS-SELF-PORTRAIT.md) · Which clues can suggest how an artist arranged a sitting without proving the exact location of the mirror?
