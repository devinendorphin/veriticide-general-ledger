# Session 2026-12-01 (evening): ledger anchor to Convention v0.2.3, Workstream B

Branch `claude/new-session-irsgah`, PR #76 (draft, opened by Claude; not merged). Task prompt: "Claude Code prompt:
IV-ter renovation, ledger anchor (Workstream B)", supplied by Endorphin. Astra 6.2 is coordinating the wider
renovation; this session was Workstream B only.

## What changed

| Commit | Author | Change |
|---|---|---|
| `5a5a66f` | Claude | Step 1 stop: `docs/handoffs/ledger-anchor-article-ii-differences-2026-12-01.md`, quoting all eleven Article II reproductions against the Convention. No ledger edit. |
| `baa2930` | Claude (applying Endorphin's ruling and the prompt) | `ledger/ledger.md` Convention Reference: eleven Article II items replaced by Convention text, verbatim, under the bold labels; four ledger notes moved into the crosswalk, each labelled "Ledger note, not Convention text."; v0.2.3 and base commit `86f3eb9` named; restitution-register block quoting IV-ter (7) and (10). |
| `60f6f35` | Claude | The IV-ter mapping status made one sentence, as the prompt asked. |
| `5a75068`, `fe1115c` | Claude | Verification packet `docs/handoffs/verify-ledger-anchor-iv-ter-2026-12-01.md`, then the diff regenerated after `60f6f35`. |

## How it went

1. **Step 1 stopped the task.** None of the eleven reproduced Article II items matched the Convention word for word.
   The prompt said to stop, report, and wait; Claude did, with the report committed so it would survive the
   container.
2. **Endorphin ruled** (below): replace all eleven verbatim, move the four notes to the crosswalk, fold both into
   the same PR, and add one packet question.
3. **The section was rebuilt by script from the Convention file**, not retyped. Checks: every quoted line in the
   section is an exact Convention line (18 of 18); all ledger text outside the section is byte-identical to
   `86f3eb9`.

## Endorphin, in their words

> 1. Replace all eleven items with the Convention's text, verbatim. Keep the bold "Art. II(…) — Name" labels as headings outside the quoted text, so citations still find their place. This brings back the base/aggravated split and the "(a) and (c) [and, for the aggravated form, (b)]" knowledge requirement.
> 2. Move the four ledger notes out of the definitions. These are the notes on II(1), II(2)(c), II(2)(d) and II(3)(a). Each goes into the crosswalk below the definitions, labelled "Ledger note, not Convention text." They're useful, but they currently read as if they were part of the instrument.
> 3. Fold this into the same Workstream B PR, as a new step before naming v0.2.3. The verification packet adds one question: "Does every Article II item now match the Convention word for word?"

## Rulings on the open PR

Endorphin, verbatim: "Rulings: (1) Keep Article II paragraphs 1–3 in the verification packet; the added question needs them. Note in the PR that the packet's "only" list was widened for that reason. (2) Update the ledger header's "Last committed" line to today's date and this branch, in this PR. Amend the PR description so the outside-section claim names this one changed line. (3) No action on Workstream A. Do not merge."

Applied: the packet keeps Article II paragraphs 1–3 and the PR says the "only" list was widened. The header's
`**Branch:**` (line 6) and `**Last committed:**` (line 7) now read `claude/new-session-irsgah` and `2026-12-01`;
these are two separate lines, so the PR's outside-section claim names both. Packet diff regenerated. Nothing on
Workstream A. Not merged.

## PR #77 (Workstream A, `codex/iv-ter-renovation`, opened by Endorphin's account)

Instruction received this session: drop all `ledger/ledger.md` changes from #77, since Workstream B is #76;
keep the template, stubs, README note and custody receipt; rebase #77 on `main` after #76 merges; add the (2-bis)
item to the decision list; mark Workstream A's verification as pending, "the Qwen PASS was a reconsideration, not
an independent review."

Applied: `b6819bb` restores `ledger/ledger.md` to `86f3eb9` on #77's branch (23 files remain changed). #77's
description now states that it does not change the ledger, carries a decision list (template adoption; the (2-bis)
item), the sequencing, and "Verification: pending." The (2-bis) item was checked against the Convention text: no
minimum interval between notice and hearing; on counter-applications, only "neither defeats nor stays the first"
and a 14-day clock "of the first order". **Not done yet:** the rebase, which waits on #76 merging.

## What did not work

- **The ledger said "reproduced" over text that was paraphrased** for at least the period since v0.2.1
  (`43c7f91`, 2026-06-24), including a II(3)(d) knowledge requirement ("elements (a)–(c)") that v0.2.1 had
  changed. Found only because the prompt required a word-for-word check before editing.
- **First draft of the restitution block used a `####` heading**, which would have put the existing Art. IV-bis
  paragraph under it. Caught on read-back before commit; changed to a bold lead.
- **The "one sentence" was first written as two**, and the first PR body disclosed the departure instead of
  fixing it. Fixed in `60f6f35`; PR body updated.

## Open, not decided

- **Workstream A** (`07-present-holder` template spec) not yet adopted by Endorphin. **Workstream D** (screen of
  the 10 packets) waits on A. **Workstream C** waits on PR #75 review case (a).

## Checks

- Developer-symmetry checker: the same four pre-existing failures. No `docs/*.md` file was added or edited (the
  new files are under `docs/handoffs/`), so the per-commit rule did not trigger.
- No `Art. II(...)` citation outside the Convention Reference section changed (script check against `86f3eb9`).
