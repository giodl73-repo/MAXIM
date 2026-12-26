---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 08-FOOD-SCIENCE.md or promote .proof/backfill/sources/culinary-history/proof-source/08-FOOD-SCIENCE.source.md after review"
proof_original: "08-FOOD-SCIENCE.md"
proof_repair_command: "proof backfill 08-FOOD-SCIENCE.md --output-source .proof/backfill/sources/culinary-history/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:culinary-history:food-science
kind: guide
module: culinary-history
section: culinary-history
title: Food Science - Maillard, Emulsification, Sous Vide, and Molecular Gastronomy
status: source-custody
source_custody: partial
current_path: culinary-history/08-FOOD-SCIENCE.md
canonical_path: culinary-history/08-FOOD-SCIENCE.md
backsource_ids: [proof-backfill:culinary-history:08-food-science, git-history:culinary-history:08-food-science]
concepts: [food, science]
root_concepts: [food, science]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Food Science — Maillard, Emulsification, Sous Vide, and Molecular Gastronomy

## The Big Picture

Food science is the application of chemistry, physics, and microbiology to understand and control what happens to food during preparation, processing, and storage. Molecular gastronomy (Adrià, Blumenthal, This, McGee) brought this to restaurant cooking in the 1990s-2000s, but the underlying principles are the same ones that explain why bread browns, why mayo doesn't separate, and why gelatin sets.

```
FOOD SCIENCE CORE DOMAINS
──────────────────────────────────────────────────────────────────────────────
HEAT CHEMISTRY:
  Maillard reaction    → browning, flavor (meat, bread, coffee)
  Caramelization       → browning, sweetness (sugar)
  Denaturation         → protein structure change (eggs, meat)
  Gelatinization       → starch swelling/gelling (thickening)

COLLOID CHEMISTRY:
  Emulsification       → oil-water interface (mayo, dressings, sauces)
  Foams                → gas-liquid interface (whipped cream, meringue)
  Gels                 → liquid trapped in polymer network (gelatin, agar, pectin)
  Sols                 → particles suspended in liquid (milk)

FLAVOR CHEMISTRY:
  Volatile compounds   → aroma (aldehydes, esters, terpenes, thiols)
  Taste compounds      → salt, acid, bitter, sweet, umami
  Texture              → mouthfeel (viscosity, fat globule size)
  Flavor interactions  → umami synergy, salt + acid amplification

PRECISION COOKING:
  Sous vide            → controlled time × temperature
  Molecular techniques → hydrocolloids, spherification, transglutaminase
```

---

## The Maillard Reaction

Maillard browning begins when a reducing sugar reacts with an amino group. Subsequent reactions can produce flavor compounds and brown pigments, with the course of the reaction affected by temperature, pH, and the ingredients present [@maillard-mechanisms-review].

### Discovery and Mechanism

Louis-Camille Maillard (French physician, 1878–1936) reported the reaction in 1912 while studying amino acid-sugar interactions in biological chemistry. He had no idea it was relevant to cooking — that application came decades later.

```
MAILLARD REACTION MECHANISM (simplified)
──────────────────────────────────────────────────────────────────────────────
REACTANTS: Amino acids + reducing sugars (glucose, fructose, lactose, etc.)
CONDITION: Temperature 140-165°C; low water activity favors reaction
           (wet surfaces → steam → temperature stuck at 100°C → no Maillard)

REACTION CASCADE:
  Amino group (-NH₂) + carbonyl (C=O of reducing sugar)
       │ Amadori rearrangement
       ▼
  Amadori product (rearranged intermediate)
       │ multiple pathways
       ▼
  100-150°C: Colorless precursors form
  150-165°C: Yellow/orange pigments form
  165-180°C: Brown pigments form (melanoidins)
  >180°C:    Darker brown + acrolein/acrylamide formation (harmful)

PRODUCTS:
  ~1,000+ distinct volatile compounds formed (aroma complexity)
  Key aroma compounds by food:
    Bread crust: furfuryl mercaptan, 2-acetyl-1-pyrroline (rice-popcorn note)
    Roasted coffee: 2-furfurylthiol, pyrazines, furanones
    Seared beef: 2-methyl-3-furanthiol, bis(2-methyl-3-furyl) disulfide
    Chocolate: pyrazines, furans, aldehydes
    French fries: acrolein, methylglyoxal (after ~180°C, some acrylamide)
```

### Maillard vs Caramelization

```
COMPARISON
──────────────────────────────────────────────────────────────────────────────
Feature          Maillard Reaction       Caramelization
─────────────────────────────────────────────────────────────────────────────
Reactants        Amino acids + sugars    Sucrose/other sugars only
Temperature      ~140-165°C (onset)      ~160°C (sucrose) / ~110°C (fructose)
pH effect        Faster in alkaline      Faster in acid or alkali
Examples         Meat, bread, coffee     Caramel candy, creme brûlée top
Flavors          Meaty, nutty, roasted   Sweet, buttery, slightly bitter
Products         Melanoidins + 1000+     Diacetyl, furaneol, hydroxymethylfurfural
                  volatiles
```

**Practical:** Adding baking soda (alkaline) to chocolate chip cookies → faster Maillard browning → darker cookie with more browning flavors. Traditional Chinese red-braised pork: sugar + alkaline soy sauce → Maillard dominates over caramelization.

---

## Emulsification

### Emulsion Types

An emulsion is a thermodynamically unstable dispersion of one liquid in another immiscible liquid. Without an emulsifier, oil and water separate immediately.

```
EMULSION TYPES
──────────────────────────────────────────────────────────────────────────────
Oil-in-Water (O/W):   Oil droplets suspended in water continuous phase
                      Examples: milk, cream, vinaigrette, mayonnaise
                      Mouthfeel: lighter, thinner

Water-in-Oil (W/O):   Water droplets suspended in oil continuous phase
                      Examples: butter, margarine, some spreads
                      Mouthfeel: richer, heavier, "greasy"

Emulsifier mechanism:
  Amphiphilic molecule (hydrophilic head + hydrophobic tail)
  Head faces water phase
  Tail faces oil phase
  Creates stable interface → prevents coalescence
```

### Key Emulsifiers in Food

| Emulsifier | Source | Application |
|-----------|--------|-------------|
| **Lecithin** | Egg yolk, soy | Mayo, chocolate, bread |
| **Mono/diglycerides** | Partial glycerol esters | Commercial bread, ice cream |
| **Protein** | Egg white, milk casein | Whipped cream, sauce |
| **Soy lecithin** | Extracted from soy | Chocolate (prevents bloom), salad dressing |
| **Mustard** | Allyl isothiocyanates + mucilage | Classic vinaigrette |

### Mayonnaise: The Canonical Emulsion

```
MAYONNAISE PHYSICS
──────────────────────────────────────────────────────────────────────────────
Composition: 70-80% oil, 10-15% water (vinegar + lemon), egg yolk, salt

Process:
  Acid (vinegar/lemon): lowers pH → denatures some proteins → better emulsification
  Egg yolk: lecithin (phosphatidylcholine) as emulsifier
            Adds LDL (lipoproteins) as secondary emulsifiers
  Mechanical energy (whisking): breaks oil into tiny droplets

Why it's stable:
  Lecithin head → water phase; lecithin tail → oil phase
  Adsorbs to oil-water interface immediately
  Steric repulsion between coated droplets → prevents coalescence
  Viscosity increase: packed droplets slow Brownian motion

Why it fails:
  Adding oil too fast → droplets too large → not enough emulsifier per droplet
  Too little emulsifier → some droplets un-coated → coalesce
  Temperature: too cold → lecithin crystallizes → fails
               too hot → protein denatures differently → fails
  Freeze → ice crystals destroy emulsion structure

Fix broken mayo: add to fresh egg yolk + acid drop by drop
```

---

## Hydrocolloids and Gelling Agents

Hydrocolloids are water-soluble (or water-dispersible) polymers that modify texture.

```
HYDROCOLLOID COMPARISON
──────────────────────────────────────────────────────────────────────────────
Agent        Source           Gelling     Temp          Key Properties
             mechanism        trigger
──────────────────────────────────────────────────────────────────────────────
Gelatin      Animal           Physical    Cool (<35°C    Melts in mouth;
             (collagen         (H-bond     to set)        thermoreversible;
             hydrolysis)       networks)  Melts ~35-40°C  gives body to
                                                          sauce/mousse
Agar         Red algae        Physical    Cool (~40°C    Sets firmer than
             (agarose)        (H-bond)    to set)        gelatin; melts ~85°C
                              Melts 85°C                 Thermoreversible
Pectin       Fruit cell       Ca²⁺ or     Cool           Jam; needs acid +
             walls            acid+sugar  (<50°C)        sugar for low-ester
                              triggers                   pectin; high-ester
                                                         needs heat
Carrageenan  Red algae        Physical +  Cool           Kappa: brittle gel;
             (sulfated        ionic       (<50°C)        Iota: elastic;
             polysaccharide)                             Lambda: no gel
                                                         (thickener only)
Methylcellu- Modified         Thermal     HOT            Unique: gels when
  lose       cellulose        REVERSE     (>55°C         heated, melts when
                              gel         to gel)        cooled; uses: hot
                                          Melts when     gel, fat substitute
                                          cool
Xanthan      Bacterial        Pseudo-     Works          Shear-thinning;
gum          (Xanthomonas)    plastic     cold or hot    low dose effective;
                                                         stabilizer/thickener
Sodium       Brown algae      Ca²⁺        Room temp      Used in spherification;
alginate     (alginic acid)   cross-                     instant gelification;
                              link                       irreversible
```

---

## Sous Vide

Sous vide (French: "under vacuum") is precision temperature cooking in a water bath. The technique was developed commercially by Bruno Goussault (food scientist) in 1974 and Georges Pralus (chef) independently for foie gras; it became mainstream in high-end kitchens in the 2000s.

```
SOUS VIDE PRINCIPLES
──────────────────────────────────────────────────────────────────────────────
Traditional cooking problem:
  Oven at 200°C → surface of steak → 200°C surface, 55°C center
  To reach 55°C center → surface overcooks to 80°C
  Result: gradient of doneness → grey ring around rare center

Sous vide solution:
  Water bath at exact target temperature (e.g., 55°C)
  Food in vacuum-sealed bag in bath
  Time (hours) → entire piece equilibrates to 55°C
  No gradient — uniform doneness throughout
  Then: high-heat sear (Maillard) immediately before serving

PASTEURIZATION WITHOUT OVERCOOKING:
  Pasteurization = time × temperature (not just temperature)
  Traditional: 72°C for 15 seconds (high-temp, very short)
  Sous vide: 55°C for 60-90 min = equivalent pasteurization
  Allows "pasteurized medium-rare" steak
  FDA tables: time-temperature equivalents for pathogen reduction

SPECIFIC APPLICATIONS:
  Chicken breast: 63°C / 1-2 hours → perfectly moist (denatures salmonella)
  Salmon: 40-45°C / 30-40 min → translucent, custard-like texture
  Egg: 63°C / 1 hour → silky runny yolk (coagulation begins ~62°C)
       65°C / 1 hour → soft-cooked yolk
  Short ribs: 55-60°C / 48-72 hours → collagen → gelatin; fork-tender
  Carrots: 84°C / 1-2 hours → perfectly cooked but intact
```

---

## Molecular Gastronomy

Ferran Adrià (elBulli, 1987-2011) and Heston Blumenthal (The Fat Duck) drove the "molecular gastronomy" movement — applying food science principles to create novel textures, presentations, and sensory experiences.

```
MOLECULAR GASTRONOMY TECHNIQUES
──────────────────────────────────────────────────────────────────────────────
SPHERIFICATION (Adrià, 2003):
  Basic: Alginate solution + calcium chloride bath
    Alginate dripped into CaCl₂ bath → calcium cross-links membrane → sphere
    Liquid interior; thin gel membrane; pops in mouth
    Example: "Olive oil caviar," mango spheres
  Reverse: Calcium in food, alginate in bath (for dairy/alcoholic spheres)

GEL NOODLES / GEL SHEETS:
  Methylcellulose noodles (hot broth → gels, dissolves in mouth)
  Agar pasta (sets at room temp, melts hot)
  Gelatin "glass" sheets

FOAMS:
  Liquid + soy lecithin → immersion blender → persistent foam
  Warm foam: use gelatin or methylcellulose in hot liquid
  Applications: beetroot foam, parmesan foam, truffle foam
  Overused in late 2000s → became parody of the style

TRANSGLUTAMINASE ("meat glue"):
  Enzyme cross-links glutamine + lysine residues in proteins
  Bonds meat pieces together (cold-set, irreversible)
  Applications: fish terrines, vegetable-bound proteins

LN₂ / CRYOGENIC:
  Liquid nitrogen: -196°C instantly freezes
  Powder (from fats/liquids): "parmesan snow," chocolate powder
  Ice cream with no ice crystals (very fast freezing → small crystals)
  Tableside drama + legitimate technique

CONTROLLED CRYSTALLIZATION:
  Tempered chocolate: specific crystal polymorph (Form V)
  Isomalt sugar sculpture: non-hygroscopic, works at lower temperature
```

---

## Flavor Chemistry

```
FLAVOR COMPOUND CATEGORIES
──────────────────────────────────────────────────────────────────────────────
CATEGORY       Key compounds          Sources/notes
──────────────────────────────────────────────────────────────────────────────
Thiols          2-furfurylthiol        Coffee (key roast aroma)
(sulfur-based)  3-methyl-1-butanethiol Protein degradation
                Mercaptans (skunk!)    Very low sensory threshold (ppb)

Aldehydes       Benzaldehyde           Almond, cherry (from amygdalin)
                Hexanal                Grassy, cucumber, cut grass
                Furfural               Caramel-bread note

Esters          Ethyl acetate          Fruity, nail polish (too much)
                Isoamyl acetate        Banana (used in synthetic banana)
                Methyl anthranilate    Grape (US Concord → synthetic grape)

Terpenes        Limonene               Citrus peel
                Linalool               Coriander, lavender, bergamot
                Geraniol               Rose, geranium

Pyrazines       2,5-dimethylpyrazine   Chocolate, roasted nuts, coffee
                2-methoxypyrazine      Bell pepper, peas (green pepper note)

Lactones        δ-decalactone          Peach, fruity
                γ-valerolactone        Coconut

UMAMI COMPOUNDS (see 07-GLOBAL-TRADITIONS.md for full treatment):
  L-glutamate (MSG), inosinate (IMP), guanylate (GMP)
  Synergistic: glutamate + IMP/GMP → 7-8× multiplier
```

---

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Browning and roast flavor | Check Maillard reactants, surface dryness, pH, temperature, time, and competing caramelization. | Wet surfaces cap temperature near boiling and block deep browning. |
| Maillard vs caramelization | Separate amino-acid/sugar reactions from sugar pyrolysis, then compare flavor and temperature range. | Similar color does not mean the same chemistry. |
| A broken emulsion | Inspect emulsifier, droplet size, oil-addition rate, shear, temperature, and water phase. | Emulsions fail when droplets coalesce faster than the stabilizer can cover them. |
| Gel selection | Compare gelatin, agar, pectin, starch, setting temperature, melting temperature, texture, and acidity. | A gel's mouthfeel depends on melting behavior, not just whether it sets. |
| Sous vide safety/quality | Use time-temperature tables, thickness, pasteurization target, sear step, and chilled storage. | Precision temperature is useful only when paired with food-safety time control. |
| Spherification or modernist gels | Track alginate, calcium, pH, ion availability, membrane thickness, and service timing. | The technique is sensitive to formulation and can continue gelling after service. |
| Protein-binding claims | Examine transglutaminase, protein surface contact, enzyme activity, labeling, texture, and safety. | "Meat glue" is a functional enzyme, not magic adhesion for any food matrix. |

---

## Cross-References

- `06-INDUSTRIAL-FOOD.md` shows where food science becomes mass production and preservation.
- `09-CONTEMPORARY.md` follows food science into molecular gastronomy, health claims, and sustainability.
- `../chemistry/00-OVERVIEW.md` supplies the molecular language behind flavor, browning, gels, and emulsions.

---

## Common Confusion Points

**Maillard reaction needs DRY surface.** Wet surface → steam → temperature stuck at 100°C → no Maillard. This is why you pat meat dry before searing; why adding sugar to a sauce before reducing prevents browning.

**Sous vide is not the same as poaching.** Poaching = uncontrolled temperature (simmering water = ~85-90°C). Sous vide = precisely controlled bath to ±0.1°C. The precision is the innovation.

**"Molecular gastronomy" flavors are not artificial.** The food itself is real; the techniques are new delivery mechanisms. Olive oil caviar contains olive oil. Parmesan foam tastes like parmesan. The aesthetic is about texture/presentation surprise, not artificial flavor.

**Food science predates molecular gastronomy by decades.** Industrial food science (starch, emulsifiers, gelling agents) has been in commercial food processing since the 1940s-1960s. Adrià et al. brought these industrial techniques into restaurant kitchens with artistic intent.

## Dairy processing and product names

- [Fermented milk names in the Codex standard](FERMENTED-MILK-NAMES-IN-THE-CODEX-STANDARD.md)
- [Curd contraction and whey drainage in cheesemaking](CURD-CONTRACTION-AND-WHEY-DRAINAGE-IN-CHEESEMAKING.md)

## Food processing and packaging

- [Reading a two-compression food texture test](READING-A-TWO-COMPRESSION-FOOD-TEXTURE-TEST.md)
- [Chocolate particles and the perception of grit](CHOCOLATE-PARTICLES-AND-THE-PERCEPTION-OF-GRIT.md)

## Household recipes as evidence

- [A level cup in Fannie Farmer’s kitchen](A-LEVEL-CUP-IN-FANNIE-FARMERS-KITCHEN.md) · Can two cooks using the same cup measure different amounts of flour?
