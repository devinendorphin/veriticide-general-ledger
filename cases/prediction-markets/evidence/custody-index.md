# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 20 · **States:** HASHED-PENDING-BACKUP 5, LOCATOR-VERIFIED 8, VERIFIED 7

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `cftc-rules` | P1 | VERIFIED | the central claim, tested | `e73829a30669…` |
| `cftc-withdraws-political-sports-ban-2026` | S1 + embedded P1 (CFTC notice / Federal Register 2026-05105) | LOCATOR-VERIFIED | II(2)(d) — the apex act (permissive-posture foreclosure of the protective wall) + II(3)(d) | `d05e062fa6bd…` |
| `death-bets-act` | P1 (sponsor) + S1 | VERIFIED | the packet's own test | `3b21180adb2b…` |
| `death-bets-law-text` | P1 | HASHED-PENDING-BACKUP | F | `b13c5c0befdb…` |
| `family-stakes` | S1 | VERIFIED | correction | `a0bc8471ee3b…` |
| `fed-paper` | P1 | VERIFIED | the good-faith case | `087a99b3dfb2…` |
| `fed-staff-forecast-accuracy` | S1 (single secondary; PENDING-PRIMARY) | LOCATOR-VERIFIED | CONTROL / good-faith anchor (Art. V protected-activity reference) | `c799a69a7788…` |
| `hearing-2026-04-16` | P1 | HASHED-PENDING-BACKUP | F | `32f25560ed63…` |
| `kalshi-candidate-enforcement-2026` | P2 (named enforcement actions) + S1 | LOCATOR-VERIFIED | II(3)(c) foreseeability + partial CONTROL (the exclusion wall, applied) | `bd297333e4d8…` |
| `offshore-market` | S1 + P1 | VERIFIED | correction | `2e3eeda57f49…` |
| `polymarket-order-2025` | P1; S1 | HASHED-PENDING-BACKUP | F | `606ca4394059…` |
| `polymarket-probe-2026` | S1 | HASHED-PENDING-BACKUP | F | `a425f0223148…` |
| `prediction-market-conflict-coverage-2026` | S1 (multiple independent outlets) | LOCATOR-VERIFIED | II(2)(c) corroboration — declaration-mode + convergence (context) | `47a122233288…` |
| `regulator-staff` | S1 (one newspaper's investigation, as reported by others) + P1 letter | VERIFIED | the open question | `176a49681188…` |
| `trump-cftc-thrive-post-2026` | P2 (Presidential statement) + S1 | LOCATOR-VERIFIED | Track B constructive authorization (executive endorsement) + Move 6 benefit reframe | `8736878886da…` |
| `trumpjr-dual-platform-roles-2026` | S1 (multiple independent outlets) | LOCATOR-VERIFIED | II(2)(c) — the operator node of the vertical stack | `3d8dd59301c4…` |
| `truth-predict-competitor-2026` | S1 | LOCATOR-VERIFIED | II(2)(c) — the competitor node of the vertical stack | `a0667933ad92…` |
| `vandyke-venezuela-insider-bet-2026` | P1 (DOJ charging release) + S1 | LOCATOR-VERIFIED | II(2)(d) + II(3)(c) — the outcome channel made concrete; foreseeability anchor | `69fc4a887e86…` |
| `vandyke-verdict` | S1 + P1 | VERIFIED | correction | `c292240aeea8…` |
| `verdict-jurors` | S2; S1 | HASHED-PENDING-BACKUP | F | `fcb9223956b2…` |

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
# from cases/prediction-markets/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

