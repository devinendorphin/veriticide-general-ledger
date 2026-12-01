# "Turning Up the Lights": animation script and production brief

**Working title:** *Turning Up the Lights: Naming the Move-Set*
**Source record:**
- `docs/naming-the-move-set-2026-11-29.md` (cited below as **N**)
- `docs/gaslighting-dilution-restore-dissolve-test-2026-11-29.md` (cited below as **T**)
- the session log `sessions/2026-11-29-naming-the-move-set.md` (**L**)

**Target runtime:** about 11 minutes, 1080p (16:9) at 30 fps. Scene 12 gives a 9:16 cut-down plan.
**Register:** formal and evidentiary, rendered vibrantly. The visuals can be joyful. The claims stay exactly as
bounded as the record.

This file is the whole handoff. The producer needs nothing else.

---

## PART A: Brief for the producing model (Opus 5.5)

You are producing a **vibrant 2D motion-graphics animation** from the script in Part C. You may build it with
code (for example Python and Manim, or HTML/SVG/Canvas rendered to video). Choose whatever produces the
cleanest result. Follow these rules.

### A1. Non-negotiable content rules

1. **Add no claims.** Every sentence of narration and every on-screen figure comes from Part C. Part D maps
   each one to its source. If timing forces a cut, cut whole lines. **Never paraphrase a hedge away.** Words
   like "untested," "under half," "not verified," "rough count" carry the evidentiary weight.
2. **Keep the grade badges.** Some on-screen claims carry a small badge:
   - **S1:** a primary or scholarly source was located.
   - **S1-sec:** located through a secondary source only.
   - **GEN:** general knowledge, not checked.

   The badges are part of the content, not decoration. Never drop one.
3. **Depict no real person.** No likeness, face, caricature, or photo of any real person: authors,
   clinicians, Sam Vaknin, journalists, anyone. Represent people as **typography** (a name set in type) or as
   **neutral abstract figures** (simple geometric silhouettes with no identifying features). Book covers
   appear as plain colored rectangles carrying the title text only. No logos or outlet branding: set outlet
   names in the film's own typeface.
4. **Non-Latin text must be exact.** Copy every Chinese, Arabic, Devanagari, Hangul, Japanese, Vietnamese,
   Bengali, and Hebrew-derived string **character for character** from Part C. Use a font with full coverage
   (for example the Noto family: Noto Sans CJK, Noto Naskh Arabic, Noto Sans Devanagari, Noto Sans Bengali).
   Arabic is right-to-left and must be shaped and joined, never shown as isolated letterforms. Show a
   transliteration and English gloss under each.
5. **No cultural costume.** Do not illustrate the idioms with stereotyped people, dress, or exoticized
   scenery. Use the **script itself** as the visual, animated as calligraphy or type, with abstract motifs
   (light, line, color fields). The idioms are presented as equals. No region gets a "primitive" or
   "ancient-mystic" visual treatment the others don't.
6. **Show uncertainty as uncertainty.** Where Part C says "untested," "gap," "unknown," or "not codable,"
   show an empty or dashed state. Never fill it with a plausible value.
7. **The operator's words are quotes.** Lines marked **[OPERATOR]** are the operator's own words. Render them
   in the quote style (A3) and never alter them. The operator is never depicted, not even as an abstract
   figure. Their words appear as text only.

### A2. Visual identity

**Central motif: the gas lamp.** The film's title and metaphor come from *Gas Light* (1938), in which a
husband dims the lamps and tells his wife she imagines it.
- A stylized gas flame recurs throughout.
- When a claim is being **flattened or dissolved**, the flame **dims** and the palette desaturates.
- When a boundary is **restored**, or a correction is made, the flame **brightens** and color floods back.
- The film ends with the lights fully up.

**Palette** (all foreground text must meet WCAG AA contrast against its background):

| Token | Hex | Use |
|---|---|---|
| `night` | `#14112B` | Base background (deep indigo) |
| `night-2` | `#221C4A` | Panels, cards |
| `gaslight` | `#FFB238` | The flame; key numbers; "restore" |
| `ember` | `#FF5E5B` | Errors, corrections, "dissolve" |
| `orchid` | `#D65DB1` | Clinical era; Vaknin section accents |
| `lagoon` | `#2EC4B6` | The historical era; verified (S1) |
| `lime` | `#B8F34A` | Target's-side era; "new" findings |
| `mist` | `#EDEAF6` | Body text |
| `dust` | `#8C86A8` | Dimmed state; GEN badges; gaps |

**Typography:**
- **Display:** a confident geometric sans (for example Space Grotesk or Inter Display).
- **Body and quotes:** a humanist serif (for example Source Serif).
- **Data:** a monospaced face (for example JetBrains Mono).
- **Non-Latin:** the Noto family, as above.

**Motion language:**
- Snappy but legible: ease-out on entry (about 250–400 ms) and ease-in on exit.
- Text holds on screen long enough to read at **about 160 words per minute**.
- Avoid flashing faster than 3 Hz (photosensitivity).

**Recurring devices:**
- **Grade badge:** a small rounded pill in the lower corner of a claim card. S1 is `lagoon`, S1-sec is
  `lagoon` outlined, GEN is `dust`.
- **Correction stamp:** an `ember` strikethrough wipes across an old claim. The corrected text then
  types in beneath, and the flame brightens one notch.
- **Boundary line:** a glowing `gaslight` contour drawn around a word. *Restoring* draws it crisp. *Dissolving*
  blurs it into fog.

### A3. Text styles

- **Quote style:** serif italic in `mist`, with a thin `gaslight` rule on the left. Operator quotes add a
  small "OPERATOR" label in monospace caps.
- **Verdict style:** a large display word (TRUE / FALSE / ROUGHLY TRUE / UNSUPPORTED / UNTESTED) on a
  colored chip: `lagoon` for supported, `ember` for false, `gaslight` for partial, `dust` for untested.

### A4. Sound

- **Bed:** warm ambient synth pad with a faint gas-hiss texture. It swells gently when the lights brighten.
- **Each part** has a light percussive motif. Keep it under the narration (VO at about −16 LUFS
  integrated, music ducked about 12 dB under VO).
- **Correction stamp:** a soft paper-tear sound. **Flame brighten:** a rising chime.
- **No sound effect** for the "dissolve" fog. Silence there is the point.

### A5. Narration

- **Voice:** a single calm, warm, precise narrator. Not breathless or "explainer-hype."
- **Pace:** about 150 words per minute. Pause about 0.5 s before each verdict.
- **Captions:** burned-in captions for all VO, plus a separate SRT file.

### A6. Deliverables

1. `turning-up-the-lights.mp4`: 1080p30, H.264, AAC.
2. `turning-up-the-lights.srt`.
3. The render source, plus a frame-accurate cue sheet listing each scene's start and end times.
4. Optional: a 9:16 cut-down of 75–90 s (Scene 12).

---

## PART B: Structure at a glance

| # | Scene | Approx. time | Core idea |
|---|---|---|---|
| 0 | Cold open: the offhand remark | 0:00–0:40 | "It's just another word for lying." |
| 1 | Title | 0:40–0:55 | The lamp lights |
| 2 | Part I: Was it born in 2017? | 0:55–2:15 | Old word, recent surge; naming ≠ incidence |
| 3 | Part II: Every age named the moves | 2:15–4:15 | Shorthands across languages and eras |
| 4 | Part III: Clusters are ancient; the vantage is new | 4:15–5:20 | Three eras of grouping |
| 5 | Part IV: The Cluster B question | 5:20–6:35 | Heterogeneity, after checking |
| 6 | Part V: Where Vaknin fits | 6:35–8:00 | Bridge, borrowings, 10-dimension tally |
| 7 | Part VI: Restore or dissolve? | 8:00–9:15 | n = 10: 7 / 2 / 0 / 1 |
| 8 | The twist: the wrong target | 9:15–9:55 | Offhand remarks are untested |
| 9 | Part VII: The analyst under audit | 9:55–10:35 | What was corrected |
| 10 | What remains open | 10:35–11:00 | Step one, not step two |
| 11 | End card | 11:00–11:10 | Lights fully up |
| 12 | 9:16 cut-down plan | — | 75–90 s |

---

## PART C: The script

Each scene gives **VISUAL**, **ON-SCREEN TEXT**, **VO** (narration), **MOTION/TRANSITION**, and **SOUND**.
Timecodes are targets. Part D sources every figure.

---

### SCENE 0: Cold open: the offhand remark (0:00–0:40)

**VISUAL**
- Darkness. A single small gas flame (`gaslight`) flickers center frame.
- Around it, abstract speech bubbles (rounded rectangles, `night-2`, no faces or figures) drift in from the
  edges, like overheard conversation.
- One bubble slides to center.

**ON-SCREEN TEXT** (in the bubble, casual sans, lowercase):
> "gaslighting? that's just another word for lying."

**MOTION**
- As the bubble settles, the flame **dims** to an ember and the frame desaturates toward `dust`.
- The word **gaslighting** in the bubble loses its edges: a soft blur, the "boundary fog" device.

**VO** (begins after 2 s of silence):
> You've probably heard it said offhandedly: that "gaslighting" is just another word for lying.

**ON-SCREEN TEXT** (quote style, OPERATOR label, fades up beside the bubble):
> [OPERATOR] "people say [offhandedly] that gaslighting is just another term for lying."
>
> [OPERATOR] "I think this belies yet more of that type of abuse."

*Production note:* the bracketed word is the operator's own correction of a dictation error. Render it with
the brackets.

**VO:**
> One person heard that remark and asked a question: is the dismissal itself part of the harm? Answering it
> took four investigations: where the word came from, whether older cultures had words for it, how these
> behaviors have been grouped, and whether the people who dismiss the word are trying to erase it.

**SOUND**
- Gas hiss only, then a low pad enters under the VO.

**TRANSITION**
- The ember flares as the title strikes.

---

### SCENE 1: Title (0:40–0:55)

**VISUAL**
- The flame grows into a stylized gas lamp: a line-art sconce in `gaslight` on `night`.
- Light spills outward in concentric rings.

**ON-SCREEN TEXT:**
> **TURNING UP THE LIGHTS**
> *Naming the move-set*

Small, lower third, monospace:
> A record from the Veriticide General Ledger · Session of 29 November 2026

**VO:** none. Music swell.

**TRANSITION**
- The rings become timeline ticks scrolling left. This is Part I.

---

### SCENE 2: Part I: Was it born in 2017? (0:55–2:15)

**ON-SCREEN TEXT** (part card, 1.5 s):
> PART I · *Was it born in 2017?*

**VO:**
> The first claim to test: that these clinical terms only existed, or only came into general use, around
> 2017. The claim splits into four parts.

**VISUAL**
- A horizontal timeline, 1930 → 2025, drawn in `mist` on `night`.
- Each milestone pops up as a card with a grade badge.

| Card | On-screen text | Badge |
|---|---|---|
| 1938 | *Gas Light*: Patrick Hamilton's play | S1 |
| 1940 · 1944 | Two film adaptations | S1 |
| 1969 | *The Lancet*: "The gas-light phenomenon" (Barton & Whitehead). Relatives manipulating a person toward **involuntary psychiatric commitment**. | S1 |
| 1981 | *Psychoanalytic Quarterly*: Calef & Weinshel, "…Gaslighting" | S1 |
| 2007 | *The Gaslight Effect*: Robin Stern | S1 |
| 2014 | *Philosophical Perspectives*: Kate Abramson, "Turning Up the Lights on Gaslighting" | S1 |

**VO** (over cards):
> The word is far older than 2017. A 1938 play gave it its name. By 1969 *The Lancet* was using it to
> describe families manipulating a relative toward psychiatric commitment. Psychoanalysts wrote about it in
> 1981, and philosophers analyzed it in 2014.

**ON-SCREEN TEXT** (verdict chip, `ember`):
> (a) "The terms only existed around 2017": **FALSE**

**VISUAL**
- The timeline compresses. A rising curve (an abstract lookup curve with no y-axis numbers except the labeled
  ones) lifts from about 2014 and climbs to 2022. Three markers sit on it.

| Marker | Text | Badge |
|---|---|---|
| 2016 | American Dialect Society: "gaslight," **Most Useful** word of the year | S1 |
| 2018 | Oxford Word of the Year **shortlist** | S1 |
| 2022 | Merriam-Webster Word of the Year · lookups **+1,740%** | S1 |

**VO:**
> What did happen is a surge in use. It began around 2014: the American Dialect Society's "most useful" word
> of 2016, Oxford's shortlist in 2018, and Merriam-Webster's Word of the Year in 2022, with lookups up one
> thousand seven hundred and forty percent.

**ON-SCREEN TEXT** (verdict chip, `gaslight`):
> (b) "It proliferated around 2017": **ROUGHLY TRUE**, though the window is about 2014–2022, not one year

**VISUAL**
- Quick pivot: a card flashes "(c) No shorthand in history?", then a "SEE PART II" arrow slides it offscreen.

**VO:**
> The third part, that history had no shorthand for these behaviors, gets its own section.

**VISUAL: the naming ≠ incidence sequence**
- A dark room drawn in line art: a few abstract objects (a chair, a box) barely visible.
- A lamp switches on, and the objects become visible.
- Caption: *Light doesn't create what's in the room.*

**VO:**
> The fourth part: that the behavior itself only became widespread after 2017. No record measures how common
> it was before, and a new name makes a behavior easier to spot. More reports could mean more behavior or
> better detection, and the data can't tell those apart.

**ON-SCREEN TEXT** (verdict chip, `dust`):
> (d) "The behavior's prevalence began after 2017": **UNSUPPORTED**. It conflates naming with incidence.

**ON-SCREEN TEXT** (small note card):
> "Gaslighting" is **not** a DSM diagnosis. It moved from a play, to clinical case writing, to everyday speech.

**SOUND**
- Each card: a soft "tick."
- Verdict chips: a low two-note tone.

**TRANSITION**
- The lamp's light spreads across a world of script. Part II.

---

### SCENE 3: Part II: Every age named the moves (2:15–4:15)

**ON-SCREEN TEXT** (part card):
> PART II · *Every age named the moves*

**VO:**
> Was there really no shorthand before the modern vocabulary? The first answer to that question leaned
> toward Europe and China. The operator pushed for global coverage across all of time, so the search went
> wider.

**ON-SCREEN TEXT** (quote style, OPERATOR):
> [OPERATOR] "I'm saying universally and across time not just ancient times plus some instances in late
> capitalism and colonialism"

**VISUAL: structure of this scene**
- Six "move families," each a chapter of about 15 s.
- Each family has its own glowing color field.
- The idioms enter as **animated calligraphy or type in their original script**. Transliteration and English
  gloss fade in beneath. A small source line sits under each (period or text).
- All cards in this scene carry a **GEN** badge unless marked otherwise.

**ON-SCREEN TEXT** (persistent corner note, small, `dust`):
> Idiom rows: general knowledge, not individually verified, unless badged.

#### 3.1 Reality inversion: making someone affirm what isn't so

**VISUAL**
- In a `lagoon` field, a line-drawn deer morphs into a horse outline and back. Abstract line art only.

| Script | Transliteration · gloss | Source line |
|---|---|---|
| **指鹿为马** | *zhǐ lù wéi mǎ* · "point at a deer and call it a horse" | *Shiji*, about 207 BCE |
| **颠倒黑白** | *diāndǎo hēibái* · "turn black and white upside down" | Classical Chinese |
| "Woe to those who call evil good… who put darkness for light" | — | Isaiah 5:20 |
| ***Faire prendre des vessies pour des lanternes*** | "make someone take bladders for lanterns" | French |
| "Who you gonna believe, me or your own eyes?" | — | *Duck Soup*, 1933 |

**VO:**
> Some phrases name reality inversion directly. In the Qin court, a chancellor brought in a deer, called it a
> horse, and noted which officials agreed. Isaiah condemns those who "put darkness for light." In the
> twentieth century it became a joke: who are you going to believe, me or your own eyes?

#### 3.2 The offender plays the victim (DARVO)

**VISUAL**
- `ember` field. Six cards arrive in a ring, one per language, then rotate slowly. The ring is the point: the
  same move, named independently.

| Script | Transliteration · gloss |
|---|---|
| **ضربني وبكى، سبقني واشتكى** | *ḍarabanī wa-bakā, sabaqanī wa-shtakā* · "he hit me and cried; he beat me to it and complained" (Arabic) |
| **उल्टा चोर कोतवाल को डांटे** | *ulṭā chor kotvāl ko ḍāṇṭe* · "the thief turns around and scolds the constable" (Hindi) |
| **적반하장** (賊反荷杖) | *jeokbanhajang* · "the thief turns and raises the stick" (Korean) |
| **贼喊捉贼** | *zéi hǎn zhuō zéi* · "the thief shouts 'stop thief'" (Chinese) |
| ***Vừa đánh trống vừa ăn cướp*** | "beating the alarm drum while robbing" (Vietnamese) |
| ***Chor-er mayer boro gola*** | "the thief's mother has the loudest voice" (Bengali) |

**VO:**
> Turning the accusation back on the accuser has independent names in at least six languages: Arabic, Hindi,
> Korean, Chinese, Vietnamese, Bengali. Each was coined separately, for the same move.

#### 3.3 "I was only joking"

**VISUAL**
- `gaslight` field. A line-art firebrand arcs across the frame and fizzles into a shrug glyph.

| Text | Source |
|---|---|
| "Like a madman who throws firebrands… is the man who deceives his neighbor and says, 'I was only joking.'" | Proverbs 26:18–19 |
| "She eats, wipes her mouth, and says, 'I have done no wrong.'" | Proverbs 30:20 |

**VO:**
> The "just joking" deflection was named about twenty-five hundred years ago.

#### 3.4 Splitting people apart (triangulation)

**VISUAL**
- `orchid` field. Two glowing dots, joined by a line, are pulled apart by a third dot weaving between them.
- For the Yoruba tale, a single hat shape, red on one side and black on the other, turns slowly between two
  dots. Each dot sees only one color.

| Name | Gloss · source |
|---|---|
| ***Mitra-bheda*** | "the separation of friends": Panchatantra, Book 1 |
| ***Bheda*** | division, one of four tools of statecraft: Arthashastra |
| ***Pisuṇā vācā*** | divisive speech: Buddhist right-speech teaching |
| ***Rechilut*** | talebearing: Jewish law (from Leviticus 19:16) |
| **Bricriu Nemthenga** | "Bricriu Poison-Tongue": Irish Ulster Cycle |
| ***Seminator di scandalo e di scisma*** | "sowers of scandal and schism": Dante, *Inferno* 28 |
| **Èṣù's two-colored hat** | Yoruba |
| ***Divide et impera*** | "divide and rule" |

**VO:**
> Splitting allies apart has a name in Sanskrit fable and Sanskrit statecraft, in Buddhist ethics, in Jewish
> law, in Irish saga, and in Dante. In a Yoruba story, Èṣù walks between two friends wearing a hat that is
> red on one side and black on the other. Each friend is sure of what they saw, and they fight.

#### 3.5 Two faces

**VISUAL**
- `lime` field. A smile shape slides aside to reveal a blade shape. Simple glyphs, no faces.

| Script | Gloss |
|---|---|
| **笑里藏刀** | "a knife hidden in a smile" (Chinese) |
| **口蜜腹剑** | "honey in the mouth, a sword in the belly" (Chinese) |
| ***Munh mein Ram, bagal mein chhuri*** | "Ram on the lips, a knife under the arm" (Hindi/Urdu) |
| ***Lempar batu sembunyi tangan*** | "throw the stone, hide the hand" (Malay/Indonesian) |
| ***Kikulacho ki nguoni mwako*** | "what bites you is in your own clothes" (Swahili) |
| ***Kūḍā naṭpu*** | "unreal friendship": Tirukkural, chapter 83 · badge **S1-sec** |
| "speak fair, think false… lie for lie" | Hávamál · badge **S1-sec** |

**VO:**
> And the hidden blade: a knife in a smile, a stone thrown by a hidden hand. The Tamil Tirukkural calls false
> friendship an anvil you get struck on when the chance comes.

#### 3.6 Rigged tests and institutional stonewalling

**VISUAL**
- `dust`-to-`gaslight` field. A cigar shape glows and must stay unburned, an impossible condition, as the
  checkmark refuses to appear.
- Then a maze of office doors labeled "HOW NOT TO DO IT."

| Name | Source |
|---|---|
| The trials of Xibalba | Popol Vuh, K'iche' Maya |
| *The Eloquent Peasant* | Middle Kingdom Egypt |
| The Circumlocution Office: "How Not To Do It" | Dickens, *Little Dorrit*, 1857 |
| *The Trial* | Kafka, 1925 |

**VO:**
> Some tests are built to be failed. In the Popol Vuh, the lords of the underworld demand a cigar kept lit
> all night and returned unburned. Dickens named the office whose motto is "how not to do it." Kafka's
> accused is never told the charge.

#### 3.7 Gaps, and the one new thing

**VISUAL**
- The world-of-script zooms out. A set of regions appears as **dashed, empty outlines** in `dust`, with no
  invented content inside.

**ON-SCREEN TEXT:**
> **Gaps:** Aboriginal Australian · Polynesian & Melanesian · Central Asian · Andean · most African languages
> beyond Swahili/Haya, Yoruba, Akan
> *A gap in the analyst's knowledge, not an absence in those cultures.*

**VO:**
> Some regions are left empty. That's a gap in what the analyst knew, not evidence that those cultures lacked
> such words. The list also leans toward traditions that were written down.

**VISUAL**
- All the idioms collapse into a single glowing word, **gaslighting**. It then appears in Korean and
  Japanese.

| Script | Note |
|---|---|
| **가스라이팅** | Korean loanword |
| **ガスライティング** | Japanese loanword |

**VO:**
> So "no shorthand in history" is false. Every era and region the search could reach with confidence had
> names for these moves. What's new is one name that crosses languages. Before, every culture had its own
> local words. Now there's a single word people can share.

**ON-SCREEN TEXT** (verdict chip, `ember`):
> (c) "For most of history, no shorthand": **FALSE**

**ON-SCREEN TEXT** (lime "NEW" chip):
> New: **one portable name**

**SOUND**
- Each family has its own percussion color.
- The DARVO ring gets a slow rotating chord.
- The gaps segment is near-silent.

**TRANSITION**
- The single word becomes the trunk of a tree. Part III.

---

### SCENE 4: Part III: Clusters are ancient; the vantage is new (4:15–5:20)

**ON-SCREEN TEXT** (part card):
> PART III · *Were these behaviors ever grouped together?*

**ON-SCREEN TEXT** (quote style, OPERATOR):
> [OPERATOR] "think about these terms as as part of a cluster of behaviors that are usually tied to folks
> with cluster B architectures I'm not going to say disorders because it's different types of order."

**VO:**
> The next question: were these behaviors always treated as separate tricks, or were they understood
> together? The answer is that grouping them is ancient. What changed is the point of view.

#### Era 1: Character and root vice (antiquity to the early modern period)

**VISUAL**
- A tree grows in `lagoon`. The root is labeled **vainglory** (*inanis gloria*, "empty glory").
- Branches sprout as "daughters," each a glowing leaf with its name.
- A second tree, **envy**, grows beside it.

| Root | Daughters | Badge |
|---|---|---|
| **Vainglory** | disobedience · boasting · hypocrisy · contention · obstinacy · discord · love of novelties | S1 |
| **Envy** | hatred · tale-bearing · detraction · joy at a neighbor's misfortune · grief at his prosperity | S1 |

Caption: *Gregory the Great, Moralia XXXI (via Aquinas)*

Around the trees, type-only cards orbit:
- Plato's tyrannical soul
- Theophrastus, *Characters*
- Proverbs 6:16–19
- 2 Timothy 3:2–5
- Bhagavad Gita 16
- The hadith of the hypocrite: "lies… breaks promises… betrays… behaves wickedly when he quarrels" (S1)
- The Confucian *xiǎorén*

**VO:**
> In the oldest groupings, these behaviors flow from a single source. Gregory the Great described pride's
> offspring as "daughters": vainglory gives birth to hypocrisy, contention, and discord, and envy gives birth
> to talebearing and detraction. Plato's tyrant, the Bhagavad Gita, and the hadith of the hypocrite all
> describe a whole character, not separate tricks.

**ON-SCREEN TEXT** (gaslight callout):
> "Order, not disorder" has precedent: Plato's master passion, Gregory's root and daughters, Kernberg's
> "personality organization."

**VO:**
> The operator's choice of "order" over "disorder" has a long precedent: a coherent organization, ruled by
> the wrong thing.

#### Era 2: The clinical gaze (1801–1980s)

**VISUAL**
- The tree's leaves fold into a stack of index cards in `orchid`, filed into a cabinet.

**ON-SCREEN TEXT** (rapid card stack, GEN badge on the stack):
> 1801 *manie sans délire* · 1835 "moral insanity" · 1888 "psychopathic inferiority" · 1914 *On Narcissism* ·
> 1941 *The Mask of Sanity* · 1975 "personality organization" · 1980 DSM-III · 2002 Dark Triad

**VO:**
> In the nineteenth and twentieth centuries the grouping moved into medicine: moral insanity, psychopathy,
> and in 1980 the modern personality-disorder categories.

#### Era 3: The playbook from the target's side (late 1990s–2010s)

**VISUAL**
- A `lime` path of footprints, each step a term. A neutral abstract figure walks it (no face), seeing each
  step light up just before arriving.

**ON-SCREEN TEXT** (each a step):
> love-bombing → idealize → devalue → discard → triangulation → smear → flying monkeys → hoovering

**VO:**
> The newest grouping describes what the target goes through, step by step. It asks "what is happening to
> me, and what comes next?" rather than "what kind of person is this?" That's the new part.

**ON-SCREEN TEXT** (summary triptych, three columns in `lagoon` / `orchid` / `lime`):
> **About the actor's soul** · **About the actor's pathology** · **About the target's experience**

**TRANSITION**
- The footprints lead to a balance scale. Part IV.

---

### SCENE 5: Part IV: The Cluster B question (5:20–6:35)

**ON-SCREEN TEXT** (part card):
> PART IV · *Is it Cluster B?*

**VO:**
> Are these behaviors the mark of Cluster B personality structure? The first answer said "strategy, not
> pathology." That answer had been carried from memory. Then the sources behind it were checked to the same
> standard as everything else.

**VISUAL: the correction**
- A card reads: **"Strategy, not pathology."**
- The **correction stamp** strikes through it in `ember`. The flame brightens one notch.

**ON-SCREEN TEXT** (typed in beneath):
> **Heterogeneous.** Different perpetrators, different engines.

**VISUAL**
- Three abstract silhouettes (identical neutral shapes, distinguished only by color and label), each with a
  small "home / outside" icon pair.

| Subtype | Label | Home / outside |
|---|---|---|
| Family-only | low pathology | 🏠 violent at home · 🌐 not outside |
| Dysphoric/borderline | psychological symptoms | 🏠 · 🌐 moderate in both |
| Generally violent/antisocial | most violent | 🏠 · 🌐 both |

Caption: *Holtzworth-Munroe & Stuart, 1994 · replications mixed; placement unstable over time* · badge
S1-sec

*Production note:* render the home/globe as simple line icons, not emoji glyphs.

**VO:**
> Typology research finds at least three kinds of perpetrator. One is violent only at home and shows little
> pathology: control is switched on where it pays, and that fits the strategy account. One shows borderline
> features. One is violent everywhere.

**VISUAL**
- A bar of 840 small dots fills in. **Fewer than half** light up `orchid` (label: "personality-disorder
  evidence"). Keep the lit fraction visually under half, and do not imply a precise percentage.

**ON-SCREEN TEXT:**
> 840 court-mandated men, four cities: **under half** showed personality-disorder evidence (Gondolf, 1999).
> Disputed as too low by Dutton. · badge S1-sec

**VO:**
> In one study of eight hundred and forty men in court-mandated programs, under half showed signs of a
> personality disorder. Another researcher argues that figure is too low. That's a large minority either
> way.

**VISUAL**
- A fourth silhouette is replaced by an **abstract building**: geometric, no logos.

**ON-SCREEN TEXT:**
> Institutions run the same moves with **no personality at all**.

**VO:**
> And institutions run the same moves with no personality at all.

**VISUAL: the second correction**
- The card **"BPD: the poorest fit"** gets the correction stamp.

**ON-SCREEN TEXT:**
> **Withdrawn.** A borderline subtype recurs in the research.

**VISUAL: the source check, Bancroft and Stark** (two book-rectangle cards, title text only)

| Card | Text | Badge |
|---|---|---|
| Bancroft, *Why Does He Do That?* (2002) | Abusers keep their conscience at work and on the street; entitlement governs at home. **A practitioner's observation, not a controlled finding.** | S1-sec |
| Stark, *Coercive Control* (2007) | Abuse as a "liberty crime." **Does not** supply the "they control themselves around authorities" evidence. Stark & Hester (2019): lawmaking has "spun far ahead of evidence-based research." | S1-sec |

**VO:**
> The check also narrowed the sources. The observation that abusers behave around their bosses comes from one
> practitioner, not from controlled research. Stark himself has written that coercive-control law has
> outrun its evidence.

**ON-SCREEN TEXT** (summary, gaslight):
> A Cluster B architecture is **a real producer for a subset**. Incentive is another. "Architecture" has to
> cover both.

**VO:**
> So the operator's framing held up better than the first answer allowed. Personality structure drives this
> for a real subset, and incentive drives it for others. No single account covers everyone.

**SOUND**
- Two paper-tear stamps.
- A rising chime after each.

**TRANSITION**
- The building's windows become a grid of ten tiles. Part V.

---

### SCENE 6: Part V: Where Vaknin fits (6:35–8:00)

**ON-SCREEN TEXT** (part card):
> PART V · *Where Sam Vaknin fits*

**ON-SCREEN TEXT** (quote style, OPERATOR):
> [OPERATOR] "I've always been curious as to where [?somevectin→Sam Vaknin] appears in this timeline"

*Production note:* the bracket shows a speech-to-text error and its correction. Render it exactly.

**VISUAL**
- **No likeness.** The name **SAM VAKNIN** set large in `orchid` type.
- A plain rectangle titled *Malignant Self-Love: Narcissism Revisited* (no cover art).

**ON-SCREEN TEXT** (fact cards, each with a badge):

| Fact | Badge |
|---|---|
| Born 1961, Kiryat Yam, Israel | S1-sec |
| Convicted 1995, three counts of securities fraud (Israel) | S1-sec |
| *Malignant Self-Love*: written 1995 by his account; first print 1999, his own press | S1-sec |
| Doctorate: Pacific Western University (California), state-approved, **no recognized accreditation located** | S1-sec |
| "Cold Therapy": **no peer-reviewed validation found** | S1-sec |

**VO:**
> Sam Vaknin's *Malignant Self-Love* first appeared in print in 1999. By his own account, he wrote it in 1995,
> after a conviction for securities fraud.

**VISUAL: borrowed vs. added**
- Two columns. Left, **BORROWED** (`lagoon`), with origin tags. Right, **ADDED** (`lime`).
- One term, **hoovering**, starts on the right, gets the correction stamp, and moves to a dashed box:
  *no coiner identified.*

| Borrowed | Origin |
|---|---|
| Narcissistic supply | Fenichel, 1938 |
| False Self | Winnicott, 1960 |
| Narcissistic injury and rage | Freud; Kohut, 1972 |
| Idealization/devaluation | Kernberg; Kohut |
| Malignant narcissism | Fromm, 1964 |

| Added | Note |
|---|---|
| Cerebral/somatic narcissist | attributed to him (Wikipedia) |
| Inverted narcissist | attributed to him (Wikipedia) |
| Cold empathy | **his own claim only** |
| The sequenced cycle: idealize → devalue → discard | — |

**VO:**
> Most of his core terms come from earlier psychoanalysts. "Narcissistic supply" is Fenichel's, from 1938.
> His own additions include the cerebral and somatic types and the "inverted narcissist." The claim that he
> coined "hoovering" didn't survive checking: no coiner could be identified. His real role was as a bridge.
> He put clinical theory into plain language and delivered it straight to the people on the receiving end. A
> great deal of the vocabulary that targets now use was written from the perpetrator's side, by someone who
> identifies as one.

**VISUAL: the ten-tile comparison**
- A 10-row board. Each row slides in with three columns (Vaknin / Clinical / Historical) and a result
  chip.
- **Animate the counting**: chips fly to four buckets at the bottom.

| # | Dimension | Result chip |
|---|---|---|
| 1 | What drives it | **Both** |
| 2 | Is anyone inside? ("nobody home") | **Neither** |
| 3 | Empathy | **Clinical** |
| 4 | Responsibility | **Mixed** |
| 5 | Can it change? ("incurable") | **Neither** |
| 6 | Where it comes from | **Partly clinical** |
| 7 | Type or dimension | **Historical** |
| 8 | Behavior laid out as a sequence | **Neither (new)** |
| 9 | Whose harm is central | **Neither (new)** |
| 10 | Who is speaking | **Partly historical** |

**ON-SCREEN TEXT** (buckets, monospace numbers):
> closer to clinical **3** · closer to historical **≈2.5** · neither **4** · mixed **1**
>
> *A rough count over ten dimensions chosen by the analyst: it shows where the differences cluster, not how
> big they are.*

**VO:**
> Compared with clinical research and with the ancient descriptions, Vaknin sits about the same distance from
> both. His strongest material is where all three agree: the craving for supply, and the gap in emotional
> empathy. His signature claims, that "nobody is home" and that narcissism can't change, are contradicted by
> clinical evidence. Narcissism declines with age on average, while people keep their position relative to
> others. His step-by-step relationship cycle is new and untested: not refuted, not validated.

**ON-SCREEN TEXT** (callout, `dust` → `gaslight`):
> **Structural note:** "nobody home" + "can't change" makes the person who could be held accountable vanish
> into a mechanism. *(A claim about the model, not about his motives.)*

**ON-SCREEN TEXT** (provenance card):
> A fraud conviction doesn't falsify the playbook. An insider's view doesn't validate it. **Each claim stands
> or falls on evidence.**

**VO:**
> Where a claim comes from doesn't settle whether it's true, in either direction. Each claim gets tested on
> its own.

**SOUND**
- Tiles click in.
- The buckets fill with a marimba run.

**TRANSITION**
- The buckets tip their chips into a field of ten documents. Part VI.

---

### SCENE 7: Part VI: Restore or dissolve? (8:00–9:15)

**ON-SCREEN TEXT** (part card):
> PART VI · *Restore or dissolve?*

**VO:**
> Back to the original question. When someone says the word is overused, do they **restore** its boundary,
> "that's not gaslighting, here's what is," or **dissolve** it, "it's all just lying, the word means
> nothing"?

**VISUAL: the boundary demo**
- The word **gaslighting** in center frame.
- Left half (RESTORE): a crisp glowing `gaslight` contour draws around the word, and two lesser words
  ("disagreement," "misremembering") sit **outside** the line.
- Right half (DISSOLVE): the contour blurs into fog, the word fades into "lying," and the flame dims.

**ON-SCREEN TEXT** (code definitions, compact):
> **RESTORE:** defines it beyond lying + names a misuse + keeps the word
>
> **DISSOLVE:** says it means nothing or only "lying," with no distinguishing definition
>
> **MIXED:** both

**VISUAL: the sample funnel**
- 15 document icons drop into a funnel.
- **5** turn `dust` with dashed outlines and a label: *failed to load, not coded.*
- **10** pass through.

**ON-SCREEN TEXT:**
> 15 in frame · **10 read** · 5 failed to load (not guessed from summaries)

**VO:**
> A sample of published pieces arguing that "gaslighting" is overused: fifteen found, ten readable. The five
> that wouldn't load were left uncoded, not guessed at.

**VISUAL: the result**
- Ten document icons sort into four bins with a satisfying drop.

| Bin | Count | Color |
|---|---|---|
| RESTORE | **7** | `gaslight` |
| MIXED | **2** | `orchid` |
| DISSOLVE | **0** | `ember` outline, empty |
| Scheme gap | **1** | `dust` |

**VO:**
> Seven restored the boundary. Two were mixed: one gave a sharp definition and then said to retire the word.
> One didn't fit the scheme: it restored a boundary by widening it. And none of the ten dissolved the term.

**ON-SCREEN TEXT:**
> **0 of 10** say, in their own voice, that it means only lying.
>
> "Lying" appears as **a misuse named in order to reject it**.

**VISUAL**
- The empty DISSOLVE bin glows faintly. The flame brightens.

**ON-SCREEN TEXT** (small, monospace):
> Single coder · search-ranked sample · coding rules **not posted before reading** (disclosed)

**SOUND**
- Ten soft drops into bins.
- Silence at the empty bin, then the chime.

**TRANSITION**
- A record-scratch freeze-frame. Scene 8.

---

### SCENE 8: The twist: the wrong target (9:15–9:55)

**VISUAL**
- Freeze. The cold-open bubble ("gaslighting? that's just another word for lying.") slides back in.
- The ten published documents shrink to one side, labeled "deliberate articles."
- The bubble sits on the other side, labeled "offhand remark."
- A dashed gulf opens between them.

**ON-SCREEN TEXT** (quote style, OPERATOR):
> [OPERATOR] "No what I meant by that phrase is that people say [offhandedly] that gaslighting is just another
> term for lying."

**VO:**
> And here's the catch. The operator's claim was never about published articles. It was about the offhand
> remark. None of those is in this sample. The question remains untested.

**ON-SCREEN TEXT** (verdict chip, `dust`):
> Offhand remarks: **UNTESTED** · 0 in sample

**VISUAL: three doors**
- Three glowing doors, each a possible explanation for the offhand remark.

| Door | Explanation |
|---|---|
| **A** | A **dissolving** move |
| **B** | A **compressed echo** of the critiques: "people use it to mean lying" → "it just means lying" |
| **C** | An accurate report of the **dictionary**: Merriam-Webster, 2022: "the act or practice of grossly misleading someone especially for one's own advantage" |

**VO:**
> Three explanations fit the remark. It could be a dissolving move. It could be a shrunken echo of the
> critics, who mention "lying" in order to reject it. Or it could be an accurate report of the dictionary,
> which now defines gaslighting as "grossly misleading someone." That definition is itself the flattening the
> operator describes, written down.

**ON-SCREEN TEXT** (the discriminating question, large):
> Ask the speaker: **What is gaslighting, beyond lying?**
>
> restates the line → **B** · cites usage → **C** · dismisses the word → **A**

**VO:**
> One question tells them apart: ask the speaker what gaslighting is, beyond lying.

**TRANSITION**
- The doors' light swings toward the camera, toward the narrator. Part VII.

---

### SCENE 9: Part VII: The analyst under audit (9:55–10:35)

**ON-SCREEN TEXT** (part card):
> PART VII · *The analyst under audit*

**VO:**
> This repository holds its own analyst to the same standard. Here is what went wrong, and what was fixed.

**VISUAL**
- A ledger page in `night-2`.
- Each error line types in, gets the **correction stamp**, and the fix types beneath. The flame brightens a
  notch with each.

| Error | Fix |
|---|---|
| Read "joking" literally | The target is **offhand remarks**, corrected at the operator's instruction |
| Said the coding rules were "fixed below," but never posted them | Disclosed; the prediction is not counted as preregistered |
| Checked Vaknin line by line; carried the supporting sources from memory | Bancroft and Stark checked; the conclusion moved **toward the operator's framing** |
| "Hoovering" attributed to Vaknin | Withdrawn: no coiner identified |
| An invented gloss for *in ixtli in yollotl* | Removed: the phrase means "a person" |
| Skipped the developer-symmetry check on four commits | Run at log time; the new docs pass |

**VO:**
> The analyst misread one word of the claim. Said the test rules were posted when they weren't. Checked the
> sources it disagreed with harder than the ones it agreed with. Credited a coinage that didn't hold up. And
> invented a gloss for a Nahuatl phrase. Each was caught and corrected on the record, and one correction moved
> the conclusion toward the operator's position.

**ON-SCREEN TEXT** (gaslight):
> The Reflexivity Clause applies to the analyst too.

**SOUND**
- Paper tears in sequence.
- The chime climbs a step each time.

---

### SCENE 10: What remains open (10:35–11:00)

**VISUAL**
- A clean board with three open threads, each a glowing loose end.

**ON-SCREEN TEXT:**
> 1. **Offhand remarks:** untested. A social-media sample needs platform access (the operator's decision).
> 2. **"Usually Cluster B":** how much is "usually"? Unresolved.
> 3. **Prevalence after 2017:** no baseline exists.

Lower band:
> These records assert a basis for **inquiry**: step one, not step two. A finding is for a tribunal.

**VO:**
> Three questions stay open. These records claim a basis for further inquiry, nothing more. A verdict is for
> a tribunal.

---

### SCENE 11: End card (11:00–11:10)

**VISUAL**
- Lights **fully up**: the whole frame floods with warm `gaslight`, and the lamp glows steady.
- The word **gaslighting** sits in the center, with its crisp boundary contour drawn.

**ON-SCREEN TEXT:**
> **The name is worth keeping. So is its edge.**

Small:
> Sources: `docs/naming-the-move-set-2026-11-29.md` · `docs/gaslighting-dilution-restore-dissolve-test-2026-11-29.md`

**VO:**
> One name now travels across languages. It's worth keeping, and so is the line that gives it its meaning.

**SOUND**
- Final swell, then the gas hiss fades to silence.

---

### SCENE 12: 9:16 cut-down plan (75–90 s)

**Order:**
1. Scene 0 (bubble + dim, 8 s)
2. Scene 2 timeline highlights: 1938 / 1969 / +1,740% (12 s)
3. Scene 3: the DARVO ring of six languages (15 s)
4. Scene 4: the three-era triptych (10 s)
5. Scene 5: the "Strategy, not pathology" correction stamp → "Heterogeneous" (10 s)
6. Scene 7: the bins, 7 / 2 / **0** / 1 (12 s)
7. Scene 8: the "UNTESTED" chip + the discriminating question (12 s)
8. Scene 11 end card (6 s)

**Rules:**
- Keep every grade badge and every hedge that appears in the shots used.
- Vertical-safe text: nothing within 8% of the top or bottom edges.
- Burned-in captions.

---

## PART D: Sources for every on-screen claim

Every on-screen figure or claim traces to the committed record. **N** = `docs/naming-the-move-set-2026-11-29.md`;
**T** = `docs/gaslighting-dilution-restore-dissolve-test-2026-11-29.md`; **L** =
`sessions/2026-11-29-naming-the-move-set.md`.

| On screen | Source |
|---|---|
| Operator quotes (Scenes 0, 3, 4, 6, 8) | N header (turns 1–4); T header (operator clarification) |
| 1938, 1940/1944, 1969 *Lancet* (commitment), 1981, 2007, 2014 | N §1 table (a), S1 |
| ADS 2016 Most Useful; Oxford 2018 shortlist; Merriam-Webster 2022 +1,740% | N §1 table (b), S1 |
| Verdicts (a)–(d) | N §1 |
| Not a DSM diagnosis | N §1, "Clinical status" |
| Idioms by move family | N §2a–2i (GEN unless badged) |
| Tirukkural ch. 83; Hávamál | N §2e, S1-sec |
| Gaps list | N §2, "Gaps" |
| 가스라이팅 / ガスライティング | N §1, "What survives in narrower form" (GEN) |
| Gregory's daughters of vainglory and envy | N §3, "Verified era-1 anchors," S1 |
| Hadith of the hypocrite (four traits) | N §3, S1 |
| Era 1/2/3 lists | N §3 table |
| "Order, not disorder" precedent | N §3 |
| Three subtypes; replications mixed; unstable placement | N §3b counter-evidence table, S1-sec |
| 840 men, "under half," Dutton dispute | N §3b, S1-sec |
| Institutions, no personality | N §3a.3; `README.md:11` |
| "Strategy, not pathology" → heterogeneous; BPD withdrawn | N §3a (revised); N §6 corrections |
| Bancroft practitioner observation; Stark does not supply selectivity; Stark & Hester 2019 quote | N §3b, S1-sec |
| Vaknin fact cards | N §4 table, S1-sec |
| Borrowed vs. added; hoovering withdrawn | N §4 "Borrowed vs. added" |
| Ten dimensions, chips, tally 3 / ≈2.5 / 4 / 1, caveat | N §5 table and tally |
| Mean decline with stable rank order | N §5 row 5 (Wetzel et al. 2020, S1) |
| Structural note; provenance card | N §5 findings |
| Restore/dissolve codes | T §1.2 |
| 15 / 10 / 5 | T §1.1 |
| 7 / 2 / 0 / 1; 0 of 10 assert "only lying" | T §2 tally and secondary codes |
| Single coder; not posted before reading | T §1 disclosure; T §4 |
| Offhand remarks untested; three rivals; Merriam-Webster definition; the discriminating question | T §3 finding 2; T §4 |
| Analyst errors and fixes | L "What did not work"; N §6; T header |
| Open items | L "Open tensions"; T §5 |
| Step one, not step two | `CLAUDE.md` ("Step one, never step two") |

**BOUNDARY:**
- The film restates committed findings and adds none.
- The idiom panels (Scene 3) are graded GEN except where badged, and the film says so on screen.
- The restore/dissolve result bounds only the claim "published overuse critiques dissolve the term." The
  film states on screen that the operator's actual target, offhand remarks, is untested.
