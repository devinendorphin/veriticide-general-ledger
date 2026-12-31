# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 18 · **States:** HASHED-PENDING-BACKUP 11, VERIFIED 7

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `bot-count-deal-leverage-2022` | S1 (reputable secondary) | VERIFIED | legibility / the concern-is-fungible tell | `4c7292c79946…` |
| `cyabra-gzero-coordinated-clusters-2024` | S1 (reputable secondary) + embedded S2 (Cyabra analysis) | VERIFIED | II(2)(d) / legibility — the swarm-substitution instance | `3f20e2acab18…` |
| `cyabra-midterms` | S2 (a company's own study) | HASHED-PENDING-BACKUP | whether it goes on | `cc0d2d1810e1…` |
| `earlier-sources` | S1 + P1 | HASHED-PENDING-BACKUP | original copies | `2223e4d3a290…` |
| `eu-action-plan` | P1 + S1 | HASHED-PENDING-BACKUP | the case's own test | `df19ec9752f2…` |
| `eu-decision` | P1 | HASHED-PENDING-BACKUP | the charge | `ceafbec18080…` |
| `inauthentic-study` | S2 (peer-reviewed study) | HASHED-PENDING-BACKUP | whether the bots went away | `382e868c2a9a…` |
| `incentive-redesign-blue-revenue-sharing` | S1/S2 (reputable secondary + analysis) | VERIFIED | II(3)(a) instrument — habitat economic substrate | `16fa585cf59f…` |
| `investor-verdict` | S1 | HASHED-PENDING-BACKUP | the 2022 dispute | `897a677a8375…` |
| `musk-bot-purge-verdict-2024` | P2 (named on-record statements) + S1 | VERIFIED | II(2)(d) — the bare-verdict half of the act (crackdown declared) | `0919d6d50541…` |
| `musk-defeat-spam-bots-2022` | P2 (named on-record statement) + S1 | VERIFIED | II(2)(c) — the purge-claim origin (care-register frame) | `37ab3478cddb…` |
| `musk-own-words` | S1, quoting his posts | HASHED-PENDING-BACKUP | the "victory" claim, tested | `fe1763eef5e6…` |
| `paid-lift-operations` | P1 (DOJ/court + Treasury) + S1 (Guardian/Forbidden Stories) | VERIFIED | II(3)(c) legibility + II(3)(a) habitat — the paid-lift node (NOT Musk-attributed) | `18d45db5c492…` |
| `post-takeover-bot-persistence` | S1/S2 (reputable secondary + academic) | HASHED-PENDING-BACKUP | legibility — no observable cessation | `8915126cd7b9…` |
| `research-api-foreclosure-2023` | S1 (reputable secondary) + embedded P1 (OSoMe/Botometer makers) | VERIFIED | II(2)(d) — measurement foreclosure | `e25533a8e861…` |
| `researcher-suit` | P1 (court) + S1 | HASHED-PENDING-BACKUP | pressure on researchers | `6e92f60c9514…` |
| `verification-survey` | S2 (peer-reviewed study) | HASHED-PENDING-BACKUP | whether people were misled | `b5c4342d5123…` |
| `x-countermeasures` | P1 (company) + S1 | HASHED-PENDING-BACKUP | the respondent's record | `c0ab7b379bc7…` |

## Custody states

- **LOCATOR-VERIFIED** — canonical URL + verbatim text preserved as a hashed transcript; original-form bytes not held.
- **HASHED-PENDING-BACKUP** — original-form artifacts (WARC/PDF/PNG) were captured and hashed into `<id>/original/manifest.json`, so the in-repo integrity record exists, **but no off-platform second custodian / backup is yet in place**, and captures made before this repo moved to an open-egress environment may include interstitial or error-page bytes for source hosts that were blocked at capture time (compare artifact sizes in the manifest). Not tribunal-grade.
- **VERIFIED** — original-form artifact hashed **and** independently backed up off-platform (a second custodian, e.g. the `the veriticide suite` Drive/GCP store) **and** confirmed to hold the real source content rather than an interstitial. This is the only tribunal-grade state.

*Reconciliation note (2026-07-02): items previously marked VERIFIED were reset to HASHED-PENDING-BACKUP because the off-platform backup that VERIFIED requires was never completed. See `docs/custody-status-2026-07-02.md`.*

## Grade legend

P1 primary artifact · P2 named on-record statement · S1 reputable secondary · S2 expert/modeling · A1 analyst inference · T1 witness testimony.
**`+ embedded P1` / `reported P1`** = held artifact is an outlet reproduction (S1); the underlying primary is pending capture — graded S1 to avoid inflation.

## Regenerate

```bash
# from cases/x-bot-swarm/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

