# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 15 · **States:** HASHED-PENDING-BACKUP 7, LOCATOR-VERIFIED 8

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `cftc-rules` | P1 | HASHED-PENDING-BACKUP | the central claim, tested | `2dec48c98c46…` |
| `cftc-withdraws-political-sports-ban-2026` | S1 + embedded P1 (CFTC notice / Federal Register 2026-05105) | LOCATOR-VERIFIED | II(2)(d) — the apex act (permissive-posture foreclosure of the protective wall) + II(3)(d) | `8c404d8c350b…` |
| `death-bets-act` | P1 (sponsor) + S1 | HASHED-PENDING-BACKUP | the packet's own test | `8e188c1c29b8…` |
| `family-stakes` | S1 | HASHED-PENDING-BACKUP | correction | `a0bc8471ee3b…` |
| `fed-paper` | P1 | HASHED-PENDING-BACKUP | the good-faith case | `087a99b3dfb2…` |
| `fed-staff-forecast-accuracy` | S1 (single secondary; PENDING-PRIMARY) | LOCATOR-VERIFIED | CONTROL / good-faith anchor (Art. V protected-activity reference) | `7ce7d23617e7…` |
| `kalshi-candidate-enforcement-2026` | P2 (named enforcement actions) + S1 | LOCATOR-VERIFIED | II(3)(c) foreseeability + partial CONTROL (the exclusion wall, applied) | `b0d6f013e5d2…` |
| `offshore-market` | S1 + P1 | HASHED-PENDING-BACKUP | correction | `2e3eeda57f49…` |
| `prediction-market-conflict-coverage-2026` | S1 (multiple independent outlets) | LOCATOR-VERIFIED | II(2)(c) corroboration — declaration-mode + convergence (context) | `bad82083d54c…` |
| `regulator-staff` | S1 (one newspaper's investigation, as reported by others) + P1 letter | HASHED-PENDING-BACKUP | the open question | `49f26fc78228…` |
| `trump-cftc-thrive-post-2026` | P2 (Presidential statement) + S1 | LOCATOR-VERIFIED | Track B constructive authorization (executive endorsement) + Move 6 benefit reframe | `68c3d7bc0c6a…` |
| `trumpjr-dual-platform-roles-2026` | S1 (multiple independent outlets) | LOCATOR-VERIFIED | II(2)(c) — the operator node of the vertical stack | `d0434dfc75d3…` |
| `truth-predict-competitor-2026` | S1 | LOCATOR-VERIFIED | II(2)(c) — the competitor node of the vertical stack | `f0f331292c76…` |
| `vandyke-venezuela-insider-bet-2026` | P1 (DOJ charging release) + S1 | LOCATOR-VERIFIED | II(2)(d) + II(3)(c) — the outcome channel made concrete; foreseeability anchor | `71b2f02a558b…` |
| `vandyke-verdict` | S1 + P1 | HASHED-PENDING-BACKUP | correction | `0d6f36d1a9a1…` |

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

