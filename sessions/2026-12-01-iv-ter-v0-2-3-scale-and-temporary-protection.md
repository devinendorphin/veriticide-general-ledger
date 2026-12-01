# Session 2026-12-01 (later): Convention v0.2.3, IV-ter scale, designation, temporary protection

Branch `ccr-792ade65-jmp25e`, PR #75 (opened by Endorphin as a draft). Merged into main at session end on
Endorphin's instruction ("Merge to Main and session log").

## What changed

| Commit | Author | Change |
|---|---|---|
| `8e7f3eb` | Claude (applying Endorphin's text) | Endorphin's diff applied verbatim: IV-ter (1-bis) scale and designation; (2-bis) temporary protection pending a determination under (2); (2) private records proved, not noticed; (7) host institution as present holder on tracing; (9) and (10) updated; Commentary "Where the forum is captured"; VI(7) restricted supplement. Provenance entry. |
| `e9b43eb` | Claude (Endorphin's decided text) | Five corrections, v0.2.3: definition moved into (1); "(2) to (6)" ranges in the Commentary enumerated; Protocol §2 supplement aligned with VI(7) and given the (2-bis) checklist; title/prose/header at v0.2.3 with a dated Amendment Note; (9)'s (2-bis) trigger rewritten. README version label; provenance entry. |
| `50197c2` | Endorphin | (1-bis) second paragraph opens "To determine whether a rule singled out one person, …" |
| `ed05ef0` | Endorphin | Restores "that those enforcing it", dropped inadvertently in `50197c2`. |

Files: `docs/convention-on-veriticide-v0.2.md`, `docs/documentation-standing-protocol-v0.1.md`,
`docs/provenance.md`, `README.md`.

## How it went

1. **Pasted diff, no comment.** Endorphin pasted a unified diff against `e61da19`. Its last hunk was one
   trailing context line short; it applied with `git apply --recount`, no wording changed.
2. **Five problems raised on application** (Claude): (1)'s text ("official practice … to a population")
   contradicted (1-bis) (settled practice; one person); two Commentary lines still said "(2) to (6)", which by
   range now included (2-bis); Protocol §2 claimed to match VI(7) and no longer did; the v0.2.2 header said "No
   existing article text is changed"; (9)'s (2-bis) trigger was circular. Endorphin decided all five, with
   their own text for (1), the (1-bis) insertion, the checklist contents, the version wording, and (9).
3. **Dangling antecedent.** Endorphin's instructed deletion of "A rule may single out one person." left "that
   person" with no antecedent. Claude applied the deletion as instructed and flagged it, proposing "Where a rule
   singles out one person, the forum shall identify…". Endorphin's fix used "whether" instead. Claude's wording
   presupposed the fact the forum has to find; conceded.
4. **Dropped enforcer.** Claude checked `50197c2` by word diff and found that besides the new opening it had
   lost "that those enforcing it". Endorphin confirmed it was inadvertent and restored it in `ed05ef0`.

## Endorphin, in their words

- "'Both' matters here. The reasonable-grounds standard applies to the rule's operation and to the risk from
  delay. The forum's authority, necessity, reversibility, and notice requirements remain operative in (2-bis)."
- "'Whether' matters here. It gives 'that person' an antecedent while leaving the forum to decide, on the
  evidence, whether the rule singled anyone out."
- "'Whether' keeps the question open. 'Those enforcing it' directs the forum back to who could make the
  exclusion stick. That matters when the person who issued an adverse decision and the person who could enforce
  a rule are two different people."
- On the checklist: "Testimony alone may suffice, and an incomplete checklist does not bar an application."
  "Record the two deadlines separately. The 48 hours run from issue of an order made without notice. The 14
  calendar days run from the first order and cover both the hearing and the decision."

## What did not work

- **Claude's proposed fix presupposed its conclusion** ("Where a rule singles out one person"). The defect was
  the same one (1-bis)'s last sentence guards against ("An adverse decision on its own establishes neither a
  rule nor a designation"): letting the framing settle the fact.
- **Claude added two things outside the five instructed corrections** (README version label; provenance
  entries) and the drafter's own wording in the v0.2.3 Amendment Note and the checklist arrangement. Each was
  stated in the same turn; Endorphin kept them.
- **Endorphin's own commit `50197c2` was described as "the only change" to one sentence, which was true, but the
  sentence carried a second, unintended deletion.** Caught by word diff, not by reading.

## Open, not decided

- **PR #75's two review cases were not run before merge.** The PR asked reviewers to test (a) a single adverse
  decision alleged to show a rule, and (b) competing requests for temporary protection where both parties need
  a fair chance to answer. No review arrived; Endorphin asked to merge. The cases stand as open tests.
- **(2-bis) moves the Convention to household scale** (temporary separation, suspension of contact). Claude
  found no conflict with Article V(4), because (2-bis) requires a forum that already has lawful power. Whether
  that holds against a reviewer's reading of V(4) is untested.
- **"Prior exclusionary regime" has a new definition.** The glossary candidate carried from the earlier
  2026-12-01 session must use the v0.2.3 text (population *or a person singled out under (1-bis)*).
- **AHC Module 5 import note** said "IV-ter (2)–(6)". Under v0.2.3 that range would include (2-bis); LATEST now
  lists them individually.
- **Hub `ATLAS.md` / `GLOSSARY.md` not checked this session** (hub repo not pulled). No contradiction found
  because none was looked for.

## Checks

- Developer-symmetry checker run at session end: the same four pre-existing failures, none touched this
  session. No dated `docs/` file was added or edited, so the per-commit rule did not trigger; it was not run
  before the earlier commits.
- PR #75 at `ed05ef0`: gitleaks passed (two runs), no conflicts, no reviews or comments at merge.
