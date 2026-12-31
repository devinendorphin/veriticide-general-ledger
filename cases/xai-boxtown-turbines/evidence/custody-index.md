# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 19 · **States:** HASHED-PENDING-BACKUP 10, VERIFIED 9

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `air-studies-both-ways` | S1 | HASHED-PENDING-BACKUP | harm not shown | `99b70835f064…` |
| `appeal-challenge` | P1 (appeal filing) + S1 (coverage) | VERIFIED | RECOGNITION-LIVE — stay-triggering appeal (the Tier-4 falsifier) | `39cdf16045e1…` |
| `board-hearing-december-2025` | S1 | HASHED-PENDING-BACKUP | no ruling on the law | `f47ff6719201…` |
| `board-mootness-denial` | S1 (local broadcast, on-record ruling) | VERIFIED | disposition — board denied appeal on mootness (~2025-12-15) | `020d8870ec1f…` |
| `chamber-defense` | P1 (party statement, adverse interest) | VERIFIED | COUNTER-REGISTER — benefit reframe (Move 6) + 'everyone runs backup' CONTROL | `2dd5202481cb…` |
| `county-answers-2025-06` | P1 | HASHED-PENDING-BACKUP | what the officials said | `e44f7a62000d…` |
| `county-epa-letters-2024` | P1 | HASHED-PENDING-BACKUP | what the officials knew | `c6038f9e9dff…` |
| `ej-harm` | S1 | VERIFIED | protected population + harm pathway — Boxtown, non-attainment, asthma/cancer | `341ebc53070c…` |
| `epa-action` | P1 (party/counsel press) — EPA + court track | VERIFIED | recognition continues in court (2026); EPA context | `5e887955716d…` |
| `epa-rule-january-2026` | P1 | HASHED-PENDING-BACKUP | what the rule was | `ee0bc9b4cb9a…` |
| `permit-01156-01pc` | P1 | HASHED-PENDING-BACKUP | the permit | `e263ad73938e…` |
| `permit-appeal-p1` | P1 (the appeal legal filing itself) | VERIFIED | authorization/recognition — the P1 appeal document | `2d32a75e021a…` |
| `permit-grant` | S1 (embeds P1: SCHD permit) | VERIFIED | authorization — SCHD permit, 15 turbines, 2025-07-02 | `cbf8eb2749a1…` |
| `selc-letter-2024-08` | P1 (dated correspondence to the regulator) | HASHED-PENDING-BACKUP | foreseeability — early notice to SCHD (2024-08-26) | `4aed56c6e35a…` |
| `selc-letter-2025-04` | P1 (dated correspondence to the regulator) | HASHED-PENDING-BACKUP | foreseeability — SELC et al. to SCHD (2025-04-09) | `d6ff85ce287a…` |
| `southaven-separate-site` | P1 | HASHED-PENDING-BACKUP | kept apart from this case | `a80b9abc10bb…` |
| `turbine-counts-and-claims` | S1 | HASHED-PENDING-BACKUP | public statements | `f9c1d8fbfc28…` |
| `turbine-survey` | S1 + ADV (SELC aerial/thermal imagery) | VERIFIED | instrument scale — 'dozens'; count CONTESTED; May removals (CONTROL) | `501ce2e9b553…` |
| `unpermitted-operation` | S1 (secondary; embeds P1 permit + SCHD determination) | VERIFIED | predicate / instrument — unpermitted operation + 'nonroad' exemption frame | `5c0e6ee35263…` |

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
# from cases/xai-boxtown-turbines/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

