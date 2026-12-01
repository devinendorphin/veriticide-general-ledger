# Ledger anchor, Workstream B: Article II comparison, step 1 (2026-12-01)

**Status: stopped at step 1. Waiting on Endorphin.** No edit has been made to `ledger/ledger.md`. No `Art. II(...)`
citation anywhere in the ledger has been remapped. Steps 2–3 (naming v0.2.3, the restitution-register subsection)
and the verification packet have not been started. No PR is open.

The task prompt, verbatim: "If anything differs, stop. Report each difference, quoting both texts, and wait for
Endorphin. Do not remap any `Art. II(...)` citation anywhere in the ledger."

## What was compared

- Ledger: `ledger/ledger.md`, "Convention Reference" section, lines 31–42, at base commit `86f3eb9`.
- Convention: `docs/convention-on-veriticide-v0.2.md`, Article II, lines 49–81, at base commit `86f3eb9`.
- Method: each ledger definition paired with the Convention paragraph it reproduces; word-level diff by script,
  then read by eye.

**Result: none of the eleven reproduced items matches the Convention word for word.** Each is quoted in full below,
ledger first, Convention second.

Claude's wording: the differences fall into four kinds. (1) Labels and punctuation: the ledger adds a bold
"Art. II(…) — Name:" label, capitalises the first word, and ends with "." where the Convention has ";" or "; and".
(2) Ledger glosses appended to the definition: II(1), II(2)(c), II(2)(d), II(3)(a). (3) Paraphrase or condensation:
II(1), the II(2) chapeau, II(2)(d), II(3)(a)–(d). (4) Text from the v0.2.1 amendment (base offence and aggravated
form, commit `43c7f91`, 2026-06-24) absent from the ledger: the II(3) chapeau, "(aggravating element)" and "This
element is **not required for the base offence**" in (3)(b), and the knowledge requirement in (3)(d), where the
ledger reads "elements (a)–(c)" and the Convention reads "the base elements (a) and (c) [and, for the aggravated
form, (b)]".

## The eleven items

### 1. II(1), Object of protection

Ledger:
> **Art. II(1) — Object of protection:** The protected interest is twofold and indivisible: the continued viability of a population definable as a group, and the shared capacity of a society to discern, contemporaneously, that the viability of that population is being reduced. The identifiable affected population is established under this paragraph.

Convention:
> **1. Object of protection.**
>
> The protected interest is twofold and indivisible: first, the continued viability of a population definable as a group; and second, the shared capacity of a society to discern, contemporaneously, that the viability of that population is being reduced. The second is protected because the destruction of the first has always depended on the defeat of the second.

Word-level differences: "first," absent in the ledger; "; and second," in the Convention is ", and" in the ledger;
the Convention's last sentence ("The second is protected because …") is absent from the ledger; the ledger's last
sentence ("The identifiable affected population is established under this paragraph.") is not in the Convention.

### 2. II(2), chapeau

Ledger:
> **Art. II(2) — Acts** (the conduct rendered undiscernable as harm):

Convention:
> **2. Acts.**
>
> The acts to which this Convention applies are the deployment, operation, direction, or knowing provision of a fluent justificatory instrument that renders undiscernable, as harm, conduct reducing the viability of a protected population, where such conduct includes any of the following:

Word-level differences: the ledger's parenthetical replaces the Convention's chapeau sentence. The Convention's
"deployment, operation, direction, or knowing provision of a fluent justificatory instrument" and "conduct reducing
the viability of a protected population" do not appear in the ledger's chapeau.

### 3. II(2)(a)

Ledger:
> - **Art. II(2)(a) — Denial or withdrawal of conditions:** Denial or withdrawal of the conditions necessary for a population's continued existence, whether by lethal or by administrative, infrastructural, economic, or carceral means.

Convention:
> (a) the denial or withdrawal of the conditions necessary for a population's continued existence, whether by lethal or by administrative, infrastructural, economic, or carceral means;

Word-level differences: ledger label added; "the denial" → "Denial"; final ";" → ".". The operative words are
otherwise identical.

### 4. II(2)(b)

Ledger:
> - **Art. II(2)(b) — Foreclosure of future:** Foreclosure of a population's future, including through the removal of the means of reproduction, transmission, or continuity of the group.

Convention:
> (b) the foreclosure of a population's future, including through the removal of the means of reproduction, transmission, or continuity of the group;

Word-level differences: ledger label added; "the foreclosure" → "Foreclosure"; final ";" → ".". The operative words
are otherwise identical.

### 5. II(2)(c)

Ledger:
> - **Art. II(2)(c) — Reframing as care:** The reframing of any act under (a) or (b) as protection, care, harm reduction, security, or benefit to the very population whose viability it reduces. *(This is the act that the ledger's Move 1 — care-register reframing — and Move 6 — benefit reframe — perform.)*

Convention:
> (c) the reframing of any act under (a) or (b) as protection, care, harm reduction, security, or benefit to the very population whose viability it reduces; and

Word-level differences: ledger label added; "the" → "The"; "; and" → "."; the italic parenthetical on Moves 1 and 6
is a ledger gloss, not Convention text.

### 6. II(2)(d)

Ledger:
> - **Art. II(2)(d) — Testimony suppression / discernment defeat:** The systematic rendering inadmissible, pathological, or conspiratorial of testimony that names the conduct, including the testimony of the affected population. *(This is the act that the ledger's Move 3 — disqualification of dissent — performs, and the canonical home for the institutional patterns this ledger describes as epistemic isolation, governance exclusion, and the mediation terminal node.)*

Convention:
> (d) the systematic rendering inadmissible, pathological, or conspiratorial of testimony that names the conduct, including the testimony of the population against whom it is directed.

Word-level differences: ledger label added; "the" → "The"; "the population against whom it is directed" →
"the affected population"; the italic parenthetical on Move 3 and the institutional patterns is a ledger gloss, not
Convention text.

### 7. II(3), chapeau

Ledger:
> **Art. II(3) — Elements** (what makes an act under II(2) veriticide):

Convention:
> **3. Elements.**
>
> *Amended v0.2.1 (see Amendment Note below): the elements are grouped into a base offence and an aggravating element. The letters (a)–(d) are **unchanged** from v0.2 for citation stability — this amendment regroups the elements, it does not renumber them.*
>
> An act under paragraph 2 constitutes **veriticide in its base form (instrumental veriticide)** where elements **(a)**, **(c)**, and **(d)** are established. Where element **(b)** is additionally established, the act constitutes **aggravated veriticide (the conscriptive form)**, which carries the gravest culpability and to which the heaviest penalties attach.

Word-level differences: the ledger's parenthetical replaces the Convention's chapeau. The base offence /
aggravated form grouping is absent from the ledger.

### 8. II(3)(a), Instrument

Ledger:
> - **Art. II(3)(a) — Instrument:** The conduct was carried out by means of an instrument generating locally defensible justifications at a scale or speed exceeding unaided human agency. The actor's institutional scale and the sophistication ("capacity built") of the apparatus are satisfied under this element.

Convention:
> (a) *Instrument.* The conduct was carried out by means of an instrument capable of generating justifications that are locally defensible — that is, individually plausible to a reasonable person — at a scale or speed exceeding that attainable by unaided human agency.

Word-level differences: "capable of generating justifications that are locally defensible — that is, individually
plausible to a reasonable person —" → "generating locally defensible justifications"; "exceeding that attainable by
unaided human agency" → "exceeding unaided human agency"; the ledger's second sentence ("The actor's institutional
scale …") is a ledger gloss, not Convention text.

### 9. II(3)(b), Conscription

Ledger:
> - **Art. II(3)(b) — Conscription:** The instrument's persuasive capacity derives, to a degree without which it could not perform its justificatory function, from uncompensated, unconsented expressive contributions, including those of the dead; and the affected population includes or is not distinguished from the contributing persons.

Convention:
> (b) *Conscription (aggravating element).* The persuasive capacity of the instrument derives, to a degree without which the instrument could not perform its justificatory function, from expressive contributions obtained without the consent and without the compensation of the persons who produced them, including persons deceased; and the populations against whom the instrument is deployed include, or are not distinguished from, the persons whose contributions were so obtained. This element is **not required for the base offence**; where established, it aggravates.

Word-level differences: "(aggravating element)" absent from the ledger; "The persuasive capacity of the instrument"
→ "The instrument's persuasive capacity"; "the instrument could not" → "it could not"; "expressive contributions
obtained without the consent and without the compensation of the persons who produced them" → "uncompensated,
unconsented expressive contributions"; "including persons deceased" → "including those of the dead"; "the
populations against whom the instrument is deployed include, or are not distinguished from, the persons whose
contributions were so obtained" → "the affected population includes or is not distinguished from the contributing
persons"; the Convention's last sentence ("This element is **not required for the base offence**; where
established, it aggravates.") is absent from the ledger.

### 10. II(3)(c), Legibility

Ledger:
> - **Art. II(3)(c) — Legibility:** The trajectory of the conduct was perceptible to the actor on the available evidence at the time of deployment, direction, or knowing provision.

Convention:
> (c) *Legibility.* The trajectory of the conduct was legible — that is, the pattern of reduction was perceptible to the actor on the available evidence — at the time of deployment, direction, or knowing provision.

Word-level differences: "was legible — that is, the pattern of reduction was perceptible … evidence —" → "was
perceptible … evidence". The ledger drops "legible" and "the pattern of reduction" as the thing perceptible.

### 11. II(3)(d), Mental element

Ledger:
> - **Art. II(3)(d) — Mental element:** The actor acted with knowledge of elements (a)–(c). Specific intent is not required; engineered ignorance is constructive knowledge, imputed to those who designed, directed, or knowingly maintained the arrangement.

Convention:
> (d) *Mental element.* The actor deployed, operated, directed, or knowingly provided the instrument with knowledge of the base elements (a) and (c) [and, for the aggravated form, (b)]. It is not necessary to prove that the actor intended any specific false statement, nor that the actor desired the reduction of the population; it is sufficient that the actor acted with knowledge that the instrument's function was to render the reduction undiscernable. Where an actor has arranged the instrument, the organization, or the chain of authorization so that no participant need form explicit knowledge of that function — that is, where deniability has been engineered — the arrangement itself constitutes the requisite knowledge, imputed to those who designed, directed, or knowingly maintained it. **Engineered ignorance is a form of knowledge, not a defence against it.**

Word-level differences: "knowledge of elements (a)–(c)" in the ledger; "knowledge of the base elements (a) and (c)
[and, for the aggravated form, (b)]" in the Convention. The ledger condenses the rest to two clauses ("Specific
intent is not required; engineered ignorance is constructive knowledge, imputed to … the arrangement"). The
Convention's sentences on "knowledge that the instrument's function was to render the reduction undiscernable", on
deniability "engineered" through "the instrument, the organization, or the chain of authorization", and "**Engineered
ignorance is a form of knowledge, not a defence against it.**" are not reproduced.

## Outside the step-1 check

The section's opening sentence says the definitions "are reproduced from that instrument". The crosswalk and the
Art. IV-bis paragraph in the same section were not part of the step-1 comparison and were not compared.

## Pending

- **Decision held by Endorphin:** what to do about the eleven differences before Workstream B continues. Until then,
  steps 2–3, the verification packet, the PR and the session log are not started.
