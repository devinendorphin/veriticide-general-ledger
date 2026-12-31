# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 22 · **States:** HASHED-PENDING-BACKUP 18, LOCATOR-VERIFIED 1, VERIFIED 3

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `citizen-count` | S1 | HASHED-PENDING-BACKUP | correction | `2874a9834215…` |
| `congress-letter` | P1 | HASHED-PENDING-BACKUP | whether anyone can check | `459a7817254d…` |
| `contestability` | S1 (journalism) + court testimony | VERIFIED | contestability failure — ELITE scores vs warrant standard | `27e642385dac…` |
| `contract-record` | P1 | HASHED-PENDING-BACKUP | the instrument | `615f61764be3…` |
| `contract` | P1 (federal award record — structured JSON) | VERIFIED | authorization/instrument — the ICE sole-source award | `45fe4672d745…` |
| `counter-register` | ADV (aggregator) + Palantir position as reported | HASHED-PENDING-BACKUP | counter-register + charge aggregator | `bcb728f09987…` |
| `dhs-ai-list` | P1 | HASHED-PENDING-BACKUP | what the public was told: DHS | `2f8c94835885…` |
| `elite-guide` | S1 + embedded P1 | HASHED-PENDING-BACKUP | the instrument | `2e1bf0b154c4…` |
| `gao-taxpayer` | S1 (report of a P1) | HASHED-PENDING-BACKUP | a second set of records | `457f8180d0fb…` |
| `harm-citizen-suit` | P1 (party press + court filing) | HASHED-PENDING-BACKUP | harm specimen — U.S. citizen wrongful arrest | `4018d3021d06…` |
| `harm-npr` | S1 (journalism) | HASHED-PENDING-BACKUP | harm pathway — people caught in the surveillance web | `bda8b7114f8d…` |
| `ice-declarations` | P1 | HASHED-PENDING-BACKUP | what the court was told | `ba8e78ae8da3…` |
| `instrument-scope` | S1 (policy journalism) | HASHED-PENDING-BACKUP | instrument scope — data fusion + functions | `d7b029817054…` |
| `medicaid-feed` | ADV/S1 (EFF report) | VERIFIED | NULL/PARTIAL — Medicaid-data feed | `b28b8b31fe5c…` |
| `medicaid-orders` | P1 | HASHED-PENDING-BACKUP | the rule | `7a94e02b4aed…` |
| `oregon-ruling` | P1 | HASHED-PENDING-BACKUP | use in the field | `3778b1c639ca…` |
| `oversight-goldman` | P1 (congressional press) | HASHED-PENDING-BACKUP | recognition-live — Goldman/Wyden/Velazquez demand | `e917cebdd540…` |
| `oversight-menendez` | P1 (congressional letter) | HASHED-PENDING-BACKUP | authorization/foreseeability — congressional oversight | `2c9de23399af…` |
| `palantir-chat` | P1 | HASHED-PENDING-BACKUP | what was left out | `66dda2118abe…` |
| `palantir-defense` | P1 (company's own published statement) | LOCATOR-VERIFIED | counter-register (first-party) — the neutral-tool defense | `f1a585602884…` |
| `palantir-letter` | P1 | HASHED-PENDING-BACKUP | what the public was told: Palantir | `bbbf834a013c…` |
| `records-suit` | P1 for the filing | HASHED-PENDING-BACKUP | whether anyone can check | `30d82754b834…` |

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
# from cases/palantir-ice-contestability/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

