---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 04-SIGNAL-FLAGS.md or promote .proof/backfill/sources/codes/proof-source/04-SIGNAL-FLAGS.source.md after review"
proof_original: "04-SIGNAL-FLAGS.md"
proof_repair_command: "proof backfill 04-SIGNAL-FLAGS.md --output-source .proof/backfill/sources/codes/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:codes:signal-flags
kind: guide
module: codes
section: codes
title: International Code of Signals - Maritime Signal Flags
status: source-custody
source_custody: partial
current_path: codes/04-SIGNAL-FLAGS.md
canonical_path: codes/04-SIGNAL-FLAGS.md
backsource_ids: [proof-backfill:codes:04-signal-flags, git-history:codes:04-signal-flags]
concepts: [signal, flags]
root_concepts: [signal, flags]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# International Code of Signals — Maritime Signal Flags

## The Big Picture

Signal flags are the maritime lingua franca: a standardized visual communication system that works across language barriers. The **International Code of Signals (ICS)**, published by the International Maritime Organization (IMO) and updated periodically, is the global standard.

```
┌──────────────────────────────────────────────────────────────────┐
│              SIGNAL FLAG SYSTEM MAP                              │
│                                                                  │
│  40 distinct flags:                                              │
│  ┌──────────────┬───────────────────────────────────────────┐    │
│  │ 26 Letter     │ One per letter A–Z, each with:            │   │
│  │ Flags         │ (1) Single-letter meaning (procedural)    │   │
│  │               │ (2) Part of multi-flag combination (ICS   │   │
│  │               │     codebook, thousands of messages)      │   │
│  ├──────────────┼───────────────────────────────────────────┤   │
│  │ 10 Numeral   │ Pennants 0–9, hoisted with letter flags   │   │
│  │ Pennants     │ for bearings, speeds, chart references    │   │
│  ├──────────────┼───────────────────────────────────────────┤   │
│  │ 3 Substitute  │ Allows same flag repeated in one hoist    │   │
│  │ Pennants      │ (can't carry two identical flags)         │   │
│  ├──────────────┼───────────────────────────────────────────┤   │
│  │ Answering    │ "I understand/am copying" pennant         │   │
│  │ Pennant      │ Dipped = "I have not yet understood"      │   │
│  └──────────────┴───────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────┘
```

---

## Single-Letter Flag Meanings (ICS A–Z)

The International Code of Signals reserves single-letter groups for frequent, important, or urgent messages. Its single-letter table lists the meaning and any conditions on the use of each signal [@nga-international-code-signals, chapter 1].

Each letter flag has a **single-letter procedural signal** — a meaning when flown alone. These are the most important signals; memorized by all mariners.

### Critical Safety Flags

```
┌──────────────────────────────────────────────────────────────┐
│                CRITICAL SAFETY FLAGS                         │
│                                                              │
│  A — Alpha  "I have a diver down; keep well clear at slow    │
│              speed" — MOST COMMONLY USED FLAG IN DIVING      │
│              Blue/white swallowtail                          │
│                                                              │
│  B — Bravo  "I am taking in, or discharging, or carrying     │
│              dangerous goods (explosives/flammable)"         │
│              Solid red                                       │
│                                                              │
│  O — Oscar  "Man overboard!" (distress/emergency)            │
│              Orange/yellow diagonal                          │
│                                                              │
│  W — Whiskey "I require medical assistance"                  │
│               Red cross on white with blue square            │
│                                                              │
│  Q — Quebec "My vessel is healthy and I request free         │
│              pratique (permission to enter port)"            │
│              Solid yellow (quarantine)                       │
│                                                              │
│  V — Victor  "I require assistance"                          │
│               Red/white/red horizontal stripes               │
└──────────────────────────────────────────────────────────────┘
```

### Full Single-Letter Alphabet

| Flag | NATO Name | Single-Letter Meaning | Visual Description |
|------|-----------|----------------------|-------------------|
| A | Alpha | Diver down; keep clear at slow speed | Blue/white swallowtail |
| B | Bravo | Dangerous goods (loading/discharging) | Solid red |
| C | Charlie | Yes / Affirmative | Blue/white/red horizontal stripes |
| D | Delta | Keep clear — vessel maneuvering with difficulty | Yellow/blue/yellow vertical stripes |
| E | Echo | Altering course to starboard | Blue/red diagonal |
| F | Foxtrot | I am disabled; communicate with me | Red diamond on white |
| G | Golf | I require a pilot (in port: pilot returning) | Yellow/blue vertical stripes |
| H | Hotel | I have a pilot on board | White/red vertical halves |
| I | India | Altering course to port | Yellow dot on black |
| J | Juliet | I am on fire with dangerous cargo; keep well clear | Blue/white/blue horizontal |
| K | Kilo | I wish to communicate with you | Yellow/blue vertical |
| L | Lima | You should stop your vessel instantly | Black/yellow/black/yellow quadrants |
| M | Mike | My vessel is stopped; no way on | White cross on blue |
| N | November | No / Negative | Blue/white checkerboard |
| O | Oscar | Man overboard | Orange/yellow diagonal halves |
| P | Papa | In harbor: vessel about to proceed to sea (Blue Peter) In sea: all persons to report on board | Blue square on white border |
| Q | Quebec | Request free pratique (vessel healthy) | Solid yellow |
| R | Romeo | *(No distinct single-letter meaning in current ICS)* | Red/yellow diagonal |
| S | Sierra | I am operating astern propulsion | White/blue vertical |
| T | Tango | Keep clear — engaged in pair trawling | Red/white/blue vertical |
| U | Uniform | You are running into danger | Red/white quadrants |
| V | Victor | I require assistance | Red/white/red horizontal |
| W | Whiskey | I require medical assistance | Red cross on white/blue |
| X | Xray | Stop your intention; watch for my signals | Blue cross on white |
| Y | Yankee | I am dragging my anchor | Red/yellow diagonal stripes |
| Z | Zulu | I require a tug / fishing vessel: shooting nets | Black/yellow/red/blue quadrants |

---

## Numeral Pennants

Numeral pennants 0–9 have a distinctive pennant (triangular) shape, easily distinguished from the square/rectangular letter flags:

```
Numeral pennants are used for:
— Bearing numbers (e.g., "enemy bearing 225°")
— Speed signals
— Time references
— Latitude/longitude in coded messages
— Course alterations

Hoisting: pennant 2 over pennant 2 over pennant 5 = bearing 225°
          Code flag over pennant 5 = "your speed is 5 knots"
```

Color scheme:
```
0 — Red/yellow alternating stripes
1 — Solid red
2 — Solid blue
3 — Red/white/red/white/red vertical stripes
4 — Red/white checkerboard (small)
5 — Yellow/blue alternating stripes
6 — Black/white horizontal stripes
7 — Yellow/red diagonal
8 — Red/white/red/white/red/white vertical
9 — Gold/black vertical
```

---

## Substitute (Repeater) Pennants

When the same flag needs to appear twice in one hoist, substitute pennants fill in:

```
┌─────────────────────────────────────────────────────────────┐
│  SUBSTITUTE PENNANTS                                        │
│                                                             │
│  1st Substitute: repeats the top flag in the hoist          │
│  2nd Substitute: repeats the second flag from top           │
│  3rd Substitute: repeats the third flag from top            │
│                                                             │
│  Example: Hoist "ALLY" (4 flags)                            │
│  A = Alpha (flag)                                           │
│  L = Lima (flag)                                            │
│  L = Lima — PROBLEM: can't hoist Lima twice                 │
│           → Use 2nd Substitute (repeats 2nd flag = Lima)    │
│  Y = Yankee (flag)                                          │
│                                                             │
│  Hoist reads top-to-bottom: Alpha / Lima / 2nd Sub / Yankee │
└─────────────────────────────────────────────────────────────┘
```

---

## Answering Pennant

```
┌─────────────────────────────────────────────────────────────┐
│  ANSWERING PENNANT (Code and Answer Pennant)                │
│                                                             │
│  Shape: Long pennant (swallowtail narrow)                   │
│  Colors: Red/white horizontal stripes                       │
│                                                             │
│  Usage:                                                     │
│  FULL HOIST (at mast):  "I understand your signal /         │
│                          message received and understood"   │
│  HALF HOIST (dipped):   "I am receiving / do not yet        │
│                          understand — repeat if needed"     │
│                                                             │
│  Also used to prefix a reply hoist in coded messages:       │
│  Sending station hoists message flags                       │
│  Receiving station hoists answering pennant at dip          │
│  When understood: hauls answering pennant to full mast      │
│  Sending station hauls down their message flags             │
│  → Protocol complete                                        │
└─────────────────────────────────────────────────────────────┘
```

---

## Multi-Flag ICS Messages

The ICS codebook contains thousands of pre-defined messages organized by category. Hoisting multiple flags encodes specific situations:

### Two-Flag Urgent Signals

The most important two-flag combinations (emergency/navigational urgency):

| Signal | Meaning |
|--------|---------|
| **AC** | I am abandoning my vessel |
| **AN** | I need a doctor |
| **BR** | I require a helicopter |
| **CB** | I require immediate assistance |
| **DV** | I am drifting |
| **FA** | Will you please tell me my position? |
| **GW** | Man overboard, please take action to pick him up |
| **IL** | I am disabled; tow me to… |
| **IT** | I am on fire |
| **JL** | You are running the risk of going aground |
| **KN** | I cannot take you in tow |
| **LO** | I am not in my correct position |
| **MG** | You should steer course... |
| **NC** | I am in distress and require immediate assistance |
| **PD** | Your navigation lights are not visible |
| **PO** | Man overboard. I am in distress |
| **QD** | I am going ahead; explosives aboard |
| **RQ** | I request a rendezvous at... |
| **SQ** | Stop immediately |
| **TR** | I cannot maneuver as required by rules |
| **UM** | The harbor is closed to traffic |
| **ZD** | Please report me to Lloyd's (London) |

### Structure of ICS Codebook

```
ICS Publication (IMO, current edition):
├── Single-letter signals (procedural, memorized)
├── Two-letter signals (urgency/common situations)
│   ├── A__ — Ship in distress (AM, AN, AC...)
│   ├── B__ — Ship movements
│   ├── C__ — Navigational/meteorological
│   ├── D__ — Distress and salvage
│   ├── E__ — Casualty
│   ├── F__ — Casualties (medical)
│   ├── G__ — Salvage/towing
│   ├── H–Z — Pilotage, weather, routing...
├── Three-letter medical signals (three flags)
│   (M__ codes cover detailed medical situations)
└── Supplementary (vessel IDs, port signals)
```

---

## Ground-to-Air Emergency Signals

When survivors on the ground need to signal aircraft, these symbols are laid out in open terrain using any available material (rocks, logs, cloth, footprints in snow):

```
┌─────────────────────────────────────────────────────────────┐
│  GROUND-TO-AIR EMERGENCY SIGNALS (ICAO/survival standard)   │
│                                                             │
│  Symbol  Meaning                                            │
│  ──────  ─────────────────────────────────────────────────  │
│    V     Require assistance                                 │
│    X     Require medical assistance                         │
│    →     Going this direction (arrow pointing route)        │
│    N     No / Negative (response)                           │
│    Y     Yes / Affirmative (response)                       │
│    LL    All is well                                        │
│    F     Need food and water                                │
│    △     Safe to land here                                  │
│    K     Tell us the direction to proceed                   │
│                                                             │
│  Minimum size: 3m long for air visibility at 1,000 ft       │
│  Better: 6–10m for high-altitude aircraft                   │
│  Contrast: dark on light ground, or light on dark           │
│  Night: fires in the symbol pattern                         │
│                                                             │
│  ICAO standard (same symbols used by militaries worldwide)  │
└─────────────────────────────────────────────────────────────┘
```

---

## Practical Flag Handling

### Hoisting Protocol

```
STANDARD FLAG COMMUNICATION SEQUENCE:

Sender                              Receiver
──────                              ────────
Prep message flags on halyard
Hoist flags to top of mast ──────→
                              Haul answering pennant to half-mast
                              (= "I see the signal, decoding")
                              ↓
                              Decode flag combination
                              ↓
                              Haul answering pennant full ──────→
Haul down message flags
(= acknowledge completion)
```

### Reading Hoist Order

Flags are **read top-to-bottom** on a single halyard. Multiple halyards: port halyard has priority over starboard if both flown simultaneously.

### International vs. NATO Usage

```
┌────────────────────────────────────────────────────────┐
│  ICS (civilian maritime): universal, IMO published     │
│  NATO Signal Book (ACP 175): military, classified      │
│                                                        │
│  NATO uses additional flags and signals not in ICS.    │
│  The 26 letter flags and their shapes/colors are       │
│  identical between ICS and NATO — only the codebook    │
│  content differs.                                      │
└────────────────────────────────────────────────────────┘
```

---

## Racing Flags

Yacht racing uses a subset with additional flags specific to race management:

| Flag | Name | Racing Meaning |
|------|------|---------------|
| P | Preparatory | "5 minutes to start" |
| I | Round end | OCS (on course side) rule in effect |
| Z | 20% penalty | Applied for premature starters |
| Black | Disqualification | Used in starts for series finals |
| S | Shortened course | Finish at next mark |
| AP | Answering pennant | Postponement indefinite |
| AP over A | Postponement | Postponed to later in day |
| N | Abandon race | Race abandoned |
| Y | Wear PFD | Personal flotation device required |
| Code flag + numeral | Individual recall | Specific boat number |

---

## Decision Cheat Sheet

| Situation | Flag to hoist |
|-----------|--------------|
| Diver in water, boat stationary | A (Alpha) — most important dive flag |
| Medical emergency aboard | W (Whiskey) |
| Man overboard | O (Oscar) |
| Vessel on fire, dangerous cargo | B (Bravo) or J (Juliet) |
| Requesting pilot | G (Golf) |
| Vessel healthy, requesting entry | Q (Quebec) |
| Distress, need immediate help | NC (two-flag: November + Charlie) |
| Vessel disabled | F (Foxtrot) |
| All good, understood | Answering pennant full hoist |
| Ready to depart port | P (Papa — Blue Peter) |

---

## Common Confusion Points

**The diving flag (A flag) vs. the US recreational diving flag (red/white diagonal)**: In US coastal waters, recreational divers commonly use a red flag with a white diagonal stripe (the "diver-down flag"). This is NOT the international ICS Alpha flag. When diving in international or offshore waters, the ICS Alpha flag (blue/white swallowtail) is the correct international signal. Both are often flown together in US waters.

**Q flag is not quarantine detained**: Q (Quebec) means "I am healthy — I request free pratique (permission to enter port)." Quarantine detention (vessel held) has different signals. "Yellow flag = quarantine" is the historical shorthand; in the ICS the Q flag means "I'm clean, please let me in."

**C (Charlie) = Yes, N (November) = No**: The most useful pair for answering yes/no questions in flag communication. Charlie = affirmative response, November = negative. Easy to confuse alphabetically.

**The ICS codebook has thousands of messages**: Single-letter signals are just the entry level. A full set of 40 signal flags can encode any message from the codebook. Most commercial vessels carry the full codebook; yachts carry the abbreviated table of most-used signals.

**"Blue Peter" = P flag**: The tradition of hoisting the P (Papa) flag — a white square on blue border — before departure dates to 18th-century naval practice. It means "vessel about to proceed to sea; all persons should come aboard." Still used in yacht clubs today to signal imminent departure.
