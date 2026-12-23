---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/world-languages/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/world-languages/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:world-languages:overview
kind: guide
module: world-languages
section: world-languages
title: World Languages - Overview and Taxonomy
status: source-custody
source_custody: partial
current_path: world-languages/00-OVERVIEW.md
canonical_path: world-languages/00-OVERVIEW.md
backsource_ids: [proof-backfill:world-languages:00-overview, git-history:world-languages:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# World Languages — Overview & Taxonomy

Continue with [Fingerspelling and Sign Language](../codes/06-FINGERSPELLING-SIGN.md) for a worked comparison.

## Signed languages

Start by comparing [handshape](HANDSHAPE-CONTRASTS-IN-AMERICAN-SIGN-LANGUAGE.md), [location](LOCATION-CONTRASTS-IN-AMERICAN-SIGN-LANGUAGE.md), and [movement](MOVEMENT-CONTRASTS-IN-AMERICAN-SIGN-LANGUAGE.md) contrasts in American Sign Language (ASL). For grammar, see [polar questions](EYEBROW-POSITION-IN-AMERICAN-SIGN-LANGUAGE-POLAR-QUESTIONS.md), [wh-question order](WORD-ORDER-IN-AMERICAN-SIGN-LANGUAGE-WH-QUESTIONS.md), and [numeral incorporation](NUMERAL-INCORPORATION-IN-AMERICAN-SIGN-LANGUAGE-TIME-EXPRESSIONS.md) in ASL, and [negation](NEGATION-IN-BRITISH-SIGN-LANGUAGE.md) in British Sign Language (BSL).

For connected signing, compare [role shift in ASL dialogue](ROLE-SHIFT-IN-AMERICAN-SIGN-LANGUAGE-DIALOGUE.md), [spatial reference in BSL narratives](SPATIAL-REFERENCE-IN-BRITISH-SIGN-LANGUAGE-NARRATIVES.md), and [turn-taking in Sign Language of the Netherlands](TURN-TAKING-CUES-IN-SIGNED-CONVERSATION.md).

For cases of intergenerational transmission, see [Language Revitalization](../oral-tradition/09-DIGITAL-PRESERVATION.md#language-revitalization-documentation-is-not-enough).

## The Big Picture: Language Family Tree

Glottolog classifies languages into families using published research on their historical relationships [@world-languages-source-00].

Every language has a family. ~7,000 living languages fall into ~130 families.
The top 10 families cover the vast majority of native speakers.

```
WORLD LANGUAGES BY FAMILY (native speakers, approx.)
=====================================================

SINO-TIBETAN (~1.4B)          INDO-EUROPEAN (~3.2B)
+-------------------+         +--------------------------------------------+
| Mandarin  ~920M   |         | ROMANCE      GERMANIC    SLAVIC    INDIC   |
| Cantonese  ~80M   |         | Spanish 475M Eng  373M Rus 154M Hindi  344M|
| Wu/Shangh  ~80M   |         | Port    232M Ger   95M Pol  45M Bengali234M|
| Min        ~74M   |         | French   77M Dutch 24M Ukr  32M Urdu    92M|
| Tibetan    ~7M    |         | Italian  65M Swed  10M Czch 10M Punjabi 92M|
|                   |         | Romanian 24M Norw   5M Serb 10M Marathi 83M|
+-------------------+         +--------------------------------------------+

AFRO-ASIATIC (~570M)
+-------------------+
| Arabic    ~274M   |
| Hausa      ~50M   |
| Amharic    ~25M   |
| Somali     ~22M   |
| Hebrew      ~5M   |
+-------------------+

IRANIAN BRANCH (Indo-European)
+--------------------------------------------+
| Persian 57M  Pashto 40M  Kurdish 20M       |
+--------------------------------------------+

JAPONIC (~125M)               KOREANIC (~77M)
+-------------------+         +-------------------+
| Japanese          |         | Korean            |
+-------------------+         +-------------------+

AUSTRONESIAN (~380M)          DRAVIDIAN (~230M)
+-------------------+         +-------------------+
| Indonesian~199M   |         | Telugu     ~82M   |
| Javanese   ~82M   |         | Tamil      ~78M   |
| Malay      ~20M   |         | Kannada    ~44M   |
| Filipino   ~28M   |         | Malayalam  ~38M   |
+-------------------+         +-------------------+

NIGER-CONGO (~440M)           TURKIC (~185M)
+-------------------+         +-------------------+
| Swahili    ~16M   |         | Turkish    ~79M   |
| Yoruba     ~44M   |         | Uzbek      ~34M   |
| Igbo       ~31M   |         | Kazakh     ~13M   |
| Zulu       ~12M   |         | Azerbaijani~10M   |
+-------------------+         +-------------------+
AUSTROASIATIC (~105M)         TAI-KADAI (~95M)
+-------------------+         +-------------------+
| Vietnamese ~76M   |         | Thai       ~36M   |
| Khmer      ~16M   |         | Zhuang     ~16M   |
+-------------------+         +-------------------+

LANGUAGE ISOLATES (no known relatives):
  Japanese (some argue Japonic family), Korean (Koreanic family — both debated as isolates)
  Basque (~1M, Europe) — true isolate
```

---

## Typological Dimensions

Every language can be characterized along these axes. These are the dimensions
that determine how "different" a language feels to an English speaker.

### 1. Word Order

```
+---------------+------------------------------------------+------------------------+
| Order         | Languages                                | Notes                  |
+---------------+------------------------------------------+------------------------+
| SVO           | English, French, Spanish, Portuguese,    | Subject-Verb-Object    |
| (most common) | Mandarin, Vietnamese, Indonesian, Swahili| "I eat rice"           |
+---------------+------------------------------------------+------------------------+
| SOV           | Japanese, Korean, Hindi/Urdu, Turkish,   | Subject-Object-Verb    |
| (2nd most)    | Persian, German (subordinate), Latin,    | "I rice eat"           |
|               | Pashto, Telugu, Tamil, Kannada           | Verb always at end     |
+---------------+------------------------------------------+------------------------+
| VSO           | Arabic (Modern Standard), Welsh, Arabic  | Verb-Subject-Object    |
|               | dialects (Classical)                     | "Eat I rice"           |
+---------------+------------------------------------------+------------------------+
| Free order    | Russian, Latin, Polish, Finnish          | Case marking carries   |
|               | (pragmatic constraints apply)            | meaning, not position  |
+---------------+------------------------------------------+------------------------+
```

### 2. Morphological Type

```
+-------------------+-------------------+----------------------------------------+
| Type              | Examples          | What it means                          |
+-------------------+-------------------+----------------------------------------+
| ISOLATING         | Mandarin,         | Words don't change form. Grammar via   |
| (analytic)        | Vietnamese,       | word order + particles.                |
|                   | Thai, Indonesian  | "我 吃 饭" — no conjugation, no case   |
+-------------------+-------------------+----------------------------------------+
| AGGLUTINATIVE     | Turkish, Japanese,| Suffixes stack up, each with one       |
|                   | Korean, Swahili,  | meaning. Predictable. Long words.      |
|                   | Finnish, Uzbek    | Turkish: "git-me-yebil-ecek-misin?"    |
+-------------------+-------------------+----------------------------------------+
| FUSIONAL          | Russian, Latin,   | Endings bundle multiple meanings.      |
| (inflectional)    | German, Spanish,  | Latin "amo" = I + love + present +    |
|                   | Greek, Arabic     | indicative + active. Unpredictable.   |
+-------------------+-------------------+----------------------------------------+
| POLYSYNTHETIC     | Inuktitut,        | Whole sentences in one word.           |
|                   | Mohawk, Navajo    | Rare in this library's top-35.         |
+-------------------+-------------------+----------------------------------------+
```

### 3. Tonality

```
+---------------------+---------------------------+----------------------------------+
| Category            | Languages                 | Notes                            |
+---------------------+---------------------------+----------------------------------+
| TONAL (many)        | Mandarin (4+neutral),     | Pitch is phonemic — "ma" with    |
|                     | Cantonese (6-9),          | 4 different tones = 4 different  |
|                     | Vietnamese (6),           | words. Must learn tones or you   |
|                     | Thai (5),                 | will not be understood.          |
|                     | Burmese (4)               |                                  |
+---------------------+---------------------------+----------------------------------+
| PITCH-ACCENT        | Japanese,                 | Pitch contour matters for some   |
|                     | (some dialects only)      | words but not as strictly tonal. |
+---------------------+---------------------------+----------------------------------+
| NON-TONAL (most)    | All European languages,   | Pitch used for intonation/        |
|                     | Arabic, Swahili, Turkish, | emotion but not word meaning.    |
|                     | Korean, Indonesian        |                                  |
+---------------------+---------------------------+----------------------------------+
```

### 4. Grammatical Gender

```
+-------------------+---------------------------+----------------------------------+
| System            | Languages                 | Notes                            |
+-------------------+---------------------------+----------------------------------+
| BINARY M/F        | Spanish, French,          | Articles and adjectives agree    |
|                   | Portuguese, Italian,      | with noun gender. Gender of many |
|                   | Arabic                    | nouns is arbitrary.              |
+-------------------+---------------------------+----------------------------------+
| THREE-WAY M/F/N   | German, Russian,          | Der/die/das (German).            |
|                   | Polish, Latin             | Three-way adjective agreement.   |
+-------------------+---------------------------+----------------------------------+
| NOUN CLASSES      | Swahili (15 classes),     | Not "gender" exactly — classes   |
| (gender extended) | Bantu languages,          | based on semantic categories     |
|                   | Yoruba                    | (animate, size, abstract, etc.)  |
+-------------------+---------------------------+----------------------------------+
| NO GENDER         | English, Mandarin,        | No agreement. Easier for some.   |
|                   | Japanese, Korean,         |                                  |
|                   | Turkish, Finnish,         |                                  |
|                   | Hungarian, Indonesian     |                                  |
+-------------------+---------------------------+----------------------------------+
```

### 5. Case System

```
+-------------------+---------------------------+----------------------------------+
| Cases             | Languages                 | Notes                            |
+-------------------+---------------------------+----------------------------------+
| NONE              | French, Spanish, English  | Word order carries grammatical   |
|                   | (mostly), Mandarin,       | relationships.                   |
|                   | Turkish (postpositions)   |                                  |
+-------------------+---------------------------+----------------------------------+
| 4-case            | German, Latin (actually 6)| NOM/ACC/DAT/GEN                  |
+-------------------+---------------------------+----------------------------------+
| 6-case            | Russian, Polish           | NOM/ACC/DAT/GEN/INS/PREP         |
+-------------------+---------------------------+----------------------------------+
| 7-case            | Latin (full), some Slavic | + LOCATIVE, VOCATIVE             |
+-------------------+---------------------------+----------------------------------+
| ERGATIVE          | Hindi/Urdu (split),       | Subject of transitive verb        |
|                   | Basque, many others       | marked differently from intrans.  |
+-------------------+---------------------------+----------------------------------+
```

---

## Scripts of the World

```
SCRIPT LANDSCAPE
================

ALPHABETS (one symbol per phoneme, vowels included)
  Latin      — English, Spanish, French, German, Portuguese, Italian,
               Polish, Romanian, Turkish, Indonesian, Vietnamese, Swahili
  Cyrillic   — Russian, Ukrainian, Bulgarian, Serbian, Kazakh, Mongolian
  Greek      — Greek
  Armenian   — Armenian
  Georgian   — Georgian

ABJADS (consonants only; vowels optional/diacritical)
  Arabic     — Arabic, Persian, Urdu, Pashto, Uyghur
  Hebrew     — Hebrew, Yiddish

ABUGIDAS (consonant+inherent vowel; other vowels as diacritics)
  Devanagari — Hindi, Marathi, Sanskrit, Nepali
  Bengali    — Bengali, Assamese
  Gurmukhi   — Punjabi
  Tamil      — Tamil
  Telugu     — Telugu
  Kannada    — Kannada
  Sinhala, Khmer, Thai, Lao, Burmese — each its own script

SYLLABARIES (one symbol per syllable)
  Hiragana   — Japanese (native Japanese words + grammar)
  Katakana   — Japanese (loanwords + emphasis)
  Hangul     — Korean (technically an "alphasyllabary" — blocks of phonemes)

LOGOGRAPHIC / MORPHO-SYLLABIC
  Chinese (Hanzi) — Mandarin, Cantonese, Classical Chinese
  Japanese (Kanji) — borrowed/adapted Chinese characters
                     Japanese uses Kanji + Hiragana + Katakana simultaneously

DIRECTIONALITY
  Left-to-right: Latin, Cyrillic, Greek, Devanagari, most Asian scripts
  Right-to-left: Arabic, Hebrew, Urdu (Nastaliq)
  Top-to-bottom: Traditional Chinese/Japanese (vertical columns), Mongolian
```

---

## Top 35 Languages by Native Speakers

```
+-----+------------------+----------+--------------------+--------+-------+--------+
| Rank| Language         | Speakers | Family             | Script | Order | Type   |
|     |                  | (native) |                    |        |       |        |
+-----+------------------+----------+--------------------+--------+-------+--------+
|  1  | Mandarin Chinese |  ~920M   | Sino-Tibetan       | Hanzi  | SVO   | Iso    |
|  2  | Spanish          |  ~475M   | Indo-Eur/Romance   | Latin  | SVO   | Fus    |
|  3  | English          |  ~373M   | Indo-Eur/Germanic  | Latin  | SVO   | Fus→Iso|
|  4  | Hindi            |  ~344M   | Indo-Eur/Indic     | Devan  | SOV   | Fus    |
|  5  | Arabic           |  ~274M   | Afro-Asiatic       | Arabic | VSO   | Fus    |
|  6  | Bengali          |  ~234M   | Indo-Eur/Indic     | Bengali| SOV   | Fus    |
|  7  | Portuguese       |  ~232M   | Indo-Eur/Romance   | Latin  | SVO   | Fus    |
|  8  | Indonesian       |  ~199M   | Austronesian       | Latin  | SVO   | Agg    |
|  9  | Russian          |  ~154M   | Indo-Eur/Slavic    | Cyr    | Free  | Fus    |
| 10  | Japanese         |  ~125M   | Japonic            | Mix    | SOV   | Agg    |
| 11  | German           |   ~95M   | Indo-Eur/Germanic  | Latin  | V2/SOV| Fus    |
| 12  | Punjabi (Lahnda) |   ~92M   | Indo-Eur/Indic     | Gurm   | SOV   | Fus    |
| 13  | Urdu             |   ~92M   | Indo-Eur/Indic     | Nastal | SOV   | Fus    |
| 14  | Javanese         |   ~82M   | Austronesian       | Latin  | SVO   | Agg    |
| 15  | Marathi          |   ~83M   | Indo-Eur/Indic     | Devan  | SOV   | Fus    |
| 16  | Telugu           |   ~82M   | Dravidian          | Telugu | SOV   | Agg    |
| 17  | Wu (Shanghai)    |   ~80M   | Sino-Tibetan       | Hanzi  | SVO   | Iso    |
| 18  | Turkish          |   ~79M   | Turkic             | Latin  | SOV   | Agg    |
| 19  | French           |   ~77M   | Indo-Eur/Romance   | Latin  | SVO   | Fus    |
| 20  | Vietnamese       |   ~76M   | Austroasiatic      | Latin+ | SVO   | Iso    |
| 21  | Korean           |   ~77M   | Koreanic           | Hangul | SOV   | Agg    |
| 22  | Tamil            |   ~78M   | Dravidian          | Tamil  | SOV   | Agg    |
| 23  | Min Chinese      |   ~74M   | Sino-Tibetan       | Hanzi  | SVO   | Iso    |
| 24  | Hausa            |   ~50M   | Afro-Asiatic/Chad  | Latin  | SVO   | Fus    |
| 25  | Italian          |   ~65M   | Indo-Eur/Romance   | Latin  | SVO   | Fus    |
| 26  | Persian (Farsi)  |   ~57M   | Indo-Eur/Iranian   | Arabic | SOV   | Fus    |
| 27  | Polish           |   ~45M   | Indo-Eur/Slavic    | Latin  | Free  | Fus    |
| 28  | Pashto           |   ~40M   | Indo-Eur/Iranian   | Arabic | SOV   | Fus    |
| 29  | Thai             |   ~36M   | Tai-Kadai          | Thai   | SVO   | Iso    |
| 30  | Amharic          |   ~25M   | Afro-Asiatic/Sem   | Geez   | SOV   | Fus    |
| 31  | Dutch            |   ~24M   | Indo-Eur/Germanic  | Latin  | V2    | Fus    |
| 32  | Burmese          |   ~33M   | Sino-Tibetan       | Burmese| SOV   | Iso-Agg|
| 33  | Cantonese        |   ~80M*  | Sino-Tibetan       | Hanzi  | SVO   | Iso    |
| 34  | Swahili          |   ~16M** | Niger-Congo/Bantu  | Latin  | SVO   | Agg    |
| 35  | Ukrainian        |   ~32M   | Indo-Eur/Slavic    | Cyr    | Free  | Fus    |
+-----+------------------+----------+--------------------+--------+-------+--------+

* Cantonese: ~80M native speakers but counted within Chinese totals elsewhere
** Swahili: ~16M native, ~80M total (L2). Critical lingua franca for East Africa.
Iso=Isolating, Fus=Fusional, Agg=Agglutinative
```

---

## Difficulty for English Speakers (FSI Rankings)

The U.S. Foreign Service Institute classifies languages by how many hours
of study a native English speaker needs to reach professional proficiency (ILR 3):

```
CATEGORY I (~600-750 hrs) — "Easier"
+-------------------------------+-------------------------------+
| Spanish        Italian        | Portuguese     French         |
| Romanian       Afrikaans      | Dutch          Norwegian      |
| Swedish        Danish         |                               |
+-------------------------------+-------------------------------+
Similar enough to English (or each other) that structure feels familiar.

CATEGORY II (~900 hrs) — "Moderate"
+-------------------------------+
| German         Indonesian     |
| Malay          Swahili        |
+-------------------------------+
Notable structural features but not radically alien.

CATEGORY III (~1100 hrs) — "Hard"
+-------------------------------+-------------------------------+
| Russian        Polish         | Hindi          Urdu           |
| Persian        Turkish        | Vietnamese     Thai           |
| Hungarian      Finnish        |                               |
+-------------------------------+-------------------------------+
New script or complex grammar, but Latin-alphabet or familiar structure.

CATEGORY IV / "Super-Hard" (~2200 hrs) — "Hardest"
+-------------------------------+-------------------------------+
| Mandarin       Cantonese      | Japanese       Korean         |
| Arabic         (all 4)        |                               |
+-------------------------------+-------------------------------+
New script + tones OR new script + radically different grammar.
2200 hrs = ~3x longer than Spanish.
```

---

## How to Read a Language Profile (this library)

Each language file (`02-SPANISH.md` through `14-LATIN-CONSTRUCTED.md`) follows:

```
+--------------------------------------------+
| 1. PROFILE BOX                             |
|    Family, order, morphology, tonal, script|
|    native speakers, FSI difficulty         |
+--------------------------------------------+
| 2. SOUND SYSTEM                            |
|    Key pronunciation rules, contrasts      |
|    with English, trap sounds               |
+--------------------------------------------+
| 3. GRAMMAR CORE                            |
|    How the language works structurally     |
|    ASCII diagrams for complex systems      |
|    (case tables, conjugation grids,        |
|     script charts where applicable)        |
+--------------------------------------------+
| 4. WRITING SYSTEM (if non-Latin)           |
|    Full character/alphabet table           |
+--------------------------------------------+
| 5. SURVIVAL CARD                           |
|    ~50 phrases / vocabulary items          |
+--------------------------------------------+
| 6. DECISION CHEAT SHEET                   |
|    Where to focus first, what to learn     |
+--------------------------------------------+
| 7. COMMON CONFUSION POINTS                 |
|    Things that always trip up learners     |
+--------------------------------------------+
```

---

## Linguistic Concepts You Need

These terms appear throughout every language profile:

```
PHONOLOGY (sound system)
  phoneme    — minimal sound unit that distinguishes meaning (b vs p in English)
  allophone  — phoneme variant; [t] in "top" vs "stop" — same phoneme, different sound
  vowel      — sounds made with open vocal tract (a, e, i, o, u + more)
  consonant  — sounds made with constriction (b, d, g, s, etc.)
  tone       — pitch used to distinguish word meaning (Mandarin, Vietnamese, Thai)

MORPHOLOGY (word structure)
  morpheme   — minimal unit of meaning ("unfriendly" = un + friend + ly)
  inflection — changing a word's form for grammatical purpose (run → ran)
  derivation — making a new word (friend → friendly)
  affix      — anything attached to a root:
               prefix (un-friend), suffix (friend-ly), infix (rare in English)
  stem       — base form after stripping inflections

SYNTAX (sentence structure)
  SVO/SOV/VSO — word order shorthand
  head-final  — modifiers before head (Japanese, Korean: "red apple" → "red apple")
  head-initial — head before modifiers (VSO languages, English mostly)
  pro-drop    — languages where subject pronouns are optional (Spanish, Italian, Japanese)
  topic       — what the sentence is ABOUT (Japanese は wa, Korean 은/는)
  focus       — the new information being highlighted
  V2          — verb-second rule: verb always in second position (German, Dutch)

PRAGMATICS
  register   — formality level (honorifics in Japanese, T-V distinction in European)
  T-V        — tu/vous (or equivalent): informal vs formal 2nd-person pronoun
  speech     — Japanese has 7 politeness levels encoded grammatically
  levels
```

---

## Language Families: What Gets Inherited

When languages are related, learners get free vocabulary:

```
ROMANCE FAMILY DIVIDEND (if you know Spanish):
  Spanish — French: ~75% vocabulary similarity
  Spanish — Italian: ~82%
  Spanish — Portuguese: ~89%

GERMANIC FAMILY DIVIDEND (if you know English):
  English → Dutch: enormous cognate overlap (water/water, huis/house)
  English → German: ~60% cognates, but grammar diverged heavily
  English → Norwegian/Swedish: surprisingly large vocabulary

SLAVIC MUTUAL INTELLIGIBILITY:
  Russian — Ukrainian: ~85% (politically charged statement but linguistically true)
  Russian — Polish: ~60% (same script helps not at all — different alphabet)
  Czech — Slovak: ~90%

WHAT DOESN'T TRANSFER:
  Sound changes are not random — they follow Grimm's Law and others,
  so "father/Vater/pater/père" are cognates. But grammar diverged independently.
  Knowing Spanish grammar helps you with French grammar;
  knowing Spanish GRAMMAR does NOT help you with Mandarin grammar.
```

---

## Decision Cheat Sheet

| Goal | Best first language | Why |
|------|--------------------|----|
| Maximum ROI on Latin scripts | Spanish | 475M speakers, easiest Romance, unlocks 5 more |
| Asian business (China) | Mandarin | Dominant, but 2200 hrs — commit seriously |
| Asian business (Japan) | Japanese | Culture-rich, 3-script system, essential for Japan |
| International travel | Spanish or French | French = 80 countries, Spanish = 20+ |
| Tech / coding docs | English — already there | Most tech is English |
| Learn fastest ever | Indonesian | No tones, no gender, no case, Latin script |
| Islamic scholarship | Arabic (MSA) | Quranic Arabic ≠ spoken dialects |
| Slavic gateway | Russian | Largest Slavic, unlocks Ukrainian/Bulgarian/Polish |
| CK2 feudal research | Latin | Everything medieval written in it |
| Beautiful writing system | Arabic or Devanagari | Calligraphy traditions |

---

## Common Confusion Points

**"Mandarin = Chinese?"**
Chinese is a family (like Romance), not a language. Mandarin, Cantonese, Wu,
Min are mutually unintelligible dialects — they share a writing system (Hanzi)
but not spoken intelligibility. "Chinese" in this library = Standard Mandarin
(Putonghua).

**"Hindi and Urdu are the same language?"**
Spoken Hindustani is mutually intelligible (Hindi and Urdu speakers can converse).
Written Hindi uses Devanagari; written Urdu uses Nastaliq (Arabic script).
At formal registers they diverge: Hindi draws from Sanskrit, Urdu from Persian/Arabic.

**"Spanish in Spain vs Latin America?"**
Mutually intelligible. Like American vs British English, but less divergent.
Key differences: vosotros (Spain plural-informal you, absent in LatAm),
pronunciation (Spain θ sound for "c/z", LatAm seseo), some vocabulary.

**"Which Arabic do I learn?"**
MSA (Modern Standard Arabic) — used in writing, news, formal speech — no one
speaks it natively. Egyptian Arabic — most widely understood dialect (media).
Gulf Arabic — business in UAE/Saudi. Levantine — Syria/Lebanon/Jordan.
Pick MSA for reading; pick a dialect for speaking.

**"Japanese and Chinese are related?"**
Not genetically. Japanese borrowed Chinese characters (kanji) ~1500 years ago
as a writing system, then adapted them. The grammars are completely different.
Korean also borrowed Chinese characters (hanja). All three share vocabulary
derived from Classical Chinese, like European languages share Latin roots.

**"Language vs dialect?"**
The linguist's joke: "A language is a dialect with an army and a navy."
Norwegian/Danish/Swedish are mutually intelligible but counted as separate languages.
Cantonese/Mandarin are not mutually intelligible but often called "Chinese dialects."
This library uses the politically recognized standard counts.


## Further reading in MAXIM

- [Amazigh Language Standardization and Tifinagh](39-AMAZIGH-STANDARDIZATION-TIFINAGH.md)

- [Hausa Tone and Writing Conventions](40-HAUSA-TONE-WRITING-CONVENTIONS.md)

- [Yorùbá Tone in Speech and Writing](41-YORUBA-TONE-SPEECH-WRITING.md)

- [Amharic and the Ethiopic Syllabary](42-AMHARIC-ETHIOPIC-SYLLABARY.md)

- [Somali Orthography and Literacy Campaigns](43-SOMALI-ORTHOGRAPHY-LITERACY-CAMPAIGNS.md)

- [Wolof in Multilingual Senegal](44-WOLOF-MULTILINGUAL-SENEGAL.md)

- [Lingala and Urban Language Contact](45-LINGALA-URBAN-LANGUAGE-CONTACT.md)

- [isiZulu Noun Classes in Discourse](46-ISIZULU-NOUN-CLASSES-DISCOURSE.md)

- [Malagasy Dialects and Historical Connections](47-MALAGASY-DIALECTS-HISTORICAL-CONNECTIONS.md)

- [Tamil Diglossia in Speech and Print](48-TAMIL-DIGLOSSIA-SPEECH-PRINT.md)

- [Bengali Registers and the Standard Language](49-BENGALI-REGISTERS-STANDARD-LANGUAGE.md)

- [Urdu and Hindi Across Speech and Script](50-URDU-HINDI-SPEECH-SCRIPT.md)

[Māori Language Transmission and Immersion](60-MAORI-LANGUAGE-TRANSMISSION-IMMERSION.md) follows language use across early childhood settings, families, and schools.

See also [World Englishes and Local Standards](64-WORLD-ENGLISHES-LOCAL-STANDARDS.md).

See also [Québécois French and Language Planning](65-QUEBECOIS-FRENCH-LANGUAGE-PLANNING.md).

See also [Italian Regional Standards and Dialect Continua](66-REGIONAL-ITALIAN-AND-DIALECTS.md).

See also [Spanish Voseo Across Regions](67-SPANISH-VOSEO.md).

See also [Everyday Latin in Inscriptions and Letters](68-EVERYDAY-LATIN-INSCRIPTIONS-LETTERS.md).

See also [Koine Greek and Documentary Papyri](69-KOINE-GREEK-DOCUMENTARY-PAPYRI.md).

See also [Nahuatl Varieties and Community Education](70-NAHUATL-VARIETIES-COMMUNITY-EDUCATION.md).

See also [Endonyms and Exonyms in Language Names](72-LANGUAGE-ENDONYMS-EXONYMS.md).

See also [Low German and Regional Schooling](74-LOW-GERMAN-REGIONAL-SCHOOLING.md).

See also [French and Nouchi in Abidjan’s Urban Registers](75-ABIDJAN-FRENCH-NOUCHI-REGISTERS.md).

See also [Aymara Evidential Marking in Narratives](80-AYMARA-EVIDENTIALITY-NARRATIVES.md).

See also [Northern and Southern Swedish Pronunciation](84-NORTHERN-SOUTHERN-SWEDISH-PRONUNCIATION.md).

See also [Haitian Creole Orthography and Education](85-HAITIAN-CREOLE-ORTHOGRAPHY-EDUCATION.md).

See also [Mapudungun Orthographic Standards](90-MAPUDUNGUN-ORTHOGRAPHIC-STANDARDS.md).

See also [Cebuano in the Visayas and Mindanao](91-CEBUANO-VISAYAS-MINDANAO.md).

See also [Nigerian English in Broadcast Speech](92-NIGERIAN-ENGLISH-BROADCASTS.md).

See also [Bokmål and Nynorsk in Norwegian Public Institutions](93-BOKMAL-NYNORSK-PUBLIC.md).

See also [Louisiana French across Generations](94-LOUISIANA-FRENCH-GENERATIONS.md).

See also [Friulian in Regional Media](95-FRIULIAN-REGIONAL-MEDIA.md).

See also [Equatoguinean Spanish and Multilingual Use](96-EQUATOGUINEAN-SPANISH.md).

See also [Latin Geographical Names on Early Printed Maps](97-LATIN-NAMES-EARLY-MAPS.md).

See also [Tsakonian and the Classification of Greek Dialects](98-TSAKONIAN-CLASSIFICATION.md).

See also [Inuktitut Syllabics and Roman Orthography](99-INUKTITUT-SYLLABICS-ROMAN.md).

See also [Tok Pisin in Papua New Guinea’s Public Institutions](100-TOK-PISIN-PUBLIC-INSTITUTIONS.md).

See also [English-Medium Schooling in Multilingual Settings](101-ENGLISH-MEDIUM-MULTILINGUAL-SCHOOLS.md).

See also [Faroese Orthography and Literacy](102-FAROESE-ORTHOGRAPHY-LITERACY.md).

See also [Picard Literary and Spoken Varieties](103-PICARD-LITERARY-SPOKEN-VARIETIES.md).

See also [Romansh Written Standards and Rumantsch Grischun](104-ROMANSH-RUMANTSCH-GRISCHUN.md).

See also [Canarian Spanish across Atlantic Networks](105-CANARIAN-SPANISH-ATLANTIC.md).

See also [Neo-Latin Correspondence and Learned Societies](106-NEO-LATIN-LEARNED-CORRESPONDENCE.md).

See also [Cypriot Greek and Register Switching](107-CYPRIOT-GREEK-REGISTER-SWITCHING.md).

See also [Kalaallisut and Grammatical Word Structure](108-KALAALLISUT-WORD-STRUCTURE.md).

See also [Bislama and Multilingual Schooling in Vanuatu](109-BISLAMA-MULTILINGUAL-SCHOOLS.md).

See also [English and isiZulu in a South African Science Classroom](110-ENGLISH-ISIZULU-IN-SCIENCE-CLASSROOMS.md).

See also [Luxembourgish in Parliamentary Speech](111-LUXEMBOURGISH-IN-PARLIAMENT.md).

See also [Norman French in the Channel Islands](112-NORMAN-FRENCH-IN-THE-CHANNEL-ISLANDS.md).

See also [Sicilian in Migration Letters](113-SICILIAN-IN-MIGRATION-LETTERS.md).

See also [Medieval Latin Charter Formulas](115-MEDIEVAL-LATIN-CHARTER-FORMULAS.md).

See also [Latin in University Disputations](116-LATIN-IN-UNIVERSITY-DISPUTATIONS.md).

See also [Tigrinya in Diaspora Publishing](118-TIGRINYA-IN-DIASPORA-PUBLISHING.md).

See also [Kichwa in Ecuadorian Schooling](119-KICHWA-IN-ECUADORIAN-SCHOOLING.md).

See also [Pennsylvania German in Newspapers](PENNSYLVANIA-GERMAN-IN-NEWSPAPERS.md).

See also [Akan Tone and Grammatical Marking](AKAN-TONE-AND-GRAMMATICAL-MARKING.md).

See also [Chickasaw Language Immersion and Reclamation](CHICKASAW-LANGUAGE-IMMERSION-AND-RECLAMATION.md).

See also [CHamoru in Public Signage](CHAMORU-IN-PUBLIC-SIGNAGE.md).

See also [Clause-Final Particles in Conversational Japanese](CLAUSE-FINAL-PARTICLES-IN-CONVERSATIONAL-JAPANESE.md).

See also [Brazilian Portuguese Regional Address Forms](BRAZILIAN-PORTUGUESE-REGIONAL-ADDRESS-FORMS.md).

See also [Cherokee Syllabary Newspaper Printing](CHEROKEE-SYLLABARY-NEWSPAPER-PRINTING.md).

See also [Marshallese Orthographic Conventions](MARSHALLESE-ORTHOGRAPHIC-CONVENTIONS.md).

See also [K’iche’ in Bilingual Municipal Communication](KICHE-IN-BILINGUAL-MUNICIPAL-COMMUNICATION.md).

See also [Rotuman Word Forms and Phrase Position](ROTUMAN-WORD-FORMS-AND-PHRASE-POSITION.md).

See also [English as a lingua franca](132-ENGLISH-AS-A-LINGUA-FRANCA.md).

See also [Syllabaries](131-SYLLABARIES.md).

See also [Modern Standard Arabic](134-MODERN-STANDARD-ARABIC.md).

See also [Arabic dialect geography](133-ARABIC-DIALECT-GEOGRAPHY.md).

See also [Standard Chinese and regional varieties](135-STANDARD-CHINESE-AND-REGIONAL-VARIETIES.md).

See also [The Latin alphabet reform in Turkey](136-THE-LATIN-ALPHABET-REFORM-IN-TURKEY.md).

See also [The Bengali language](137-BENGALI-LANGUAGE.md).

See also [Cantonese](138-CANTONESE.md).

See also [National varieties of Standard German](139-NATIONAL-VARIETIES-OF-STANDARD-GERMAN.md).

See also [Francophone language institutions](140-FRANCOPHONE-LANGUAGE-INSTITUTIONS.md).

See also [Hong Kong written Cantonese in public signage](141-HONG-KONG-WRITTEN-CANTONESE-PUBLIC-SIGNAGE.md).

See also [Portuguese in multilingual Luxembourg](PORTUGUESE-IN-MULTILINGUAL-LUXEMBOURG.md).

See also [The branches of Indo-European](BRANCHES-OF-INDO-EUROPEAN.md).

See also [French as a school subject and a medium of instruction](FRENCH-AS-A-SCHOOL-SUBJECT-AND-MEDIUM-OF-INSTRUCTION.md).

See also [Afroasiatic languages](AFROASIATIC-LANGUAGES.md).

See also [Russian in United Nations proceedings](RUSSIAN-IN-UNITED-NATIONS-PROCEEDINGS.md).

See also [Niger-Congo and Atlantic-Congo languages](NIGER-CONGO-AND-ATLANTIC-CONGO-LANGUAGES.md).

See also [Arabic in multilingual Morocco](ARABIC-IN-MULTILINGUAL-MOROCCO.md).

See also [Austroasiatic languages](AUSTROASIATIC-LANGUAGES.md).

See also [English in India's Union government](ENGLISH-IN-INDIAS-UNION-GOVERNMENT.md).

See also [Austronesian languages](AUSTRONESIAN-LANGUAGES.md).

See also [Dravidian languages](DRAVIDIAN-LANGUAGES.md).

See also [Uralic languages](URALIC-LANGUAGES.md).

See also [Quechuan languages](QUECHUAN-LANGUAGES.md).

See also [Korean speech levels](KOREAN-SPEECH-LEVELS.md).

See also [Pama–Nyungan languages](PAMA-NYUNGAN-LANGUAGES.md).

## Caucasian Language Families

- [Northeast Caucasian Languages](NORTHEAST-CAUCASIAN-LANGUAGES.md)
- [Northwest Caucasian Languages](NORTHWEST-CAUCASIAN-LANGUAGES.md)
- [Kartvelian Languages](KARTVELIAN-LANGUAGES.md)

## Indigenous Language Families of the Americas

- [Tupian Languages](TUPIAN-LANGUAGES.md)
- [Arawakan Languages](ARAWAKAN-LANGUAGES.md)

## Related Asian Language Coverage

- [Hmong–Mien Languages](HMONG-MIEN-LANGUAGES.md)
- [Mongolic Languages](MONGOLIC-LANGUAGES.md)
- [Tungusic Languages](TUNGUSIC-LANGUAGES.md)
- [Kra–Dai Languages](KRA-DAI-LANGUAGES.md)

## Related language reference articles

- [Itelmen within Chukotko-Kamchatkan](ITELMEN-WITHIN-CHUKOTKO-KAMCHATKAN.md)

## English grammar and usage articles

- [English auxiliary verbs](ENGLISH-AUXILIARY-VERBS.md)
- [English articles and generic reference](ENGLISH-ARTICLES-AND-GENERIC-REFERENCE.md)
- [English tag questions](ENGLISH-TAG-QUESTIONS.md)
- [English relative clauses](ENGLISH-RELATIVE-CLAUSES.md)
- [English tense and aspect](ENGLISH-TENSE-AND-ASPECT.md)
- [English phrasal verbs](ENGLISH-PHRASAL-VERBS.md)
- [English counterfactual conditionals](ENGLISH-COUNTERFACTUAL-CONDITIONALS.md)
- [English cleft sentences](ENGLISH-CLEFT-SENTENCES.md)

## Related language structures

- [Kinyarwanda noun phrases and agreement](KINYARWANDA-NOUN-PHRASES-AND-AGREEMENT.md)
- [Luganda verbal agreement and subject marking](LUGANDA-VERBAL-AGREEMENT-AND-SUBJECT-MARKING.md)
- [Shona noun classes and narratives](SHONA-NOUN-CLASSES-AND-NARRATIVES.md)
- [Sundanese vowel patterns and spelling](SUNDANESE-VOWEL-PATTERNS-AND-SPELLING.md)


## Related language structure

- [Hebrew binyanim and argument structure](HEBREW-BINYANIM-AND-ARGUMENT-STRUCTURE.md)
- [Ugaritic poetic conjunctions](UGARITIC-POETIC-CONJUNCTIONS.md)
- [Maltese plural patterns in borrowed vocabulary](MALTESE-PLURAL-PATTERNS-IN-BORROWED-VOCABULARY.md)
- [Akkadian construct phrases](AKKADIAN-CONSTRUCT-PHRASES.md)
- [Aramaic noun states in Biblical Aramaic](ARAMAIC-NOUN-STATES-IN-BIBLICAL-ARAMAIC.md)
- [Lateral fricatives in Modern South Arabian](LATERAL-FRICATIVES-IN-MODERN-SOUTH-ARABIAN.md)
