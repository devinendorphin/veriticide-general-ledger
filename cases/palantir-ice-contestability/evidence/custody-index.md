# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 22 · **States:** HASHED-PENDING-BACKUP 6, LOCATOR-VERIFIED 1, VERIFIED 15

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `citizen-count` | S1 | VERIFIED | correction | `2874a9834215…` |
| `congress-letter` | P1 | VERIFIED | whether anyone can check | `459a7817254d…` |
| `contestability` | S1 (journalism) + court testimony | VERIFIED | contestability failure — ELITE scores vs warrant standard | `f925903e9a93…` |
| `contract-record` | P1 | VERIFIED | the instrument | `615f61764be3…` |
| `contract` | P1 (federal award record — structured JSON) | VERIFIED | authorization/instrument — the ICE sole-source award | `3e1cf026063b…` |
| `counter-register` | ADV (aggregator) + Palantir position as reported | HASHED-PENDING-BACKUP | counter-register + charge aggregator | `5ec8e744f161…` |
| `dhs-ai-list` | P1 | VERIFIED | what the public was told: DHS | `b7cf28a85fbb…` |
| `elite-guide` | S1 + embedded P1 | VERIFIED | the instrument | `2e1bf0b154c4…` |
| `gao-taxpayer` | S1 (report of a P1) | VERIFIED | a second set of records | `457f8180d0fb…` |
| `harm-citizen-suit` | P1 (party press + court filing) | HASHED-PENDING-BACKUP | harm specimen — U.S. citizen wrongful arrest | `60d54a874ea9…` |
| `harm-npr` | S1 (journalism) | HASHED-PENDING-BACKUP | harm pathway — people caught in the surveillance web | `19db01ce1f25…` |
| `ice-declarations` | P1 | VERIFIED | what the court was told | `38a067e00aaf…` |
| `instrument-scope` | S1 (policy journalism) | HASHED-PENDING-BACKUP | instrument scope — data fusion + functions | `4e768845838a…` |
| `medicaid-feed` | ADV/S1 (EFF report) | VERIFIED | NULL/PARTIAL — Medicaid-data feed | `97011fa3d915…` |
| `medicaid-orders` | P1 | VERIFIED | the rule | `7a94e02b4aed…` |
| `oregon-ruling` | P1 | VERIFIED | use in the field | `3778b1c639ca…` |
| `oversight-goldman` | P1 (congressional press) | HASHED-PENDING-BACKUP | recognition-live — Goldman/Wyden/Velazquez demand | `50cfb67e38d3…` |
| `oversight-menendez` | P1 (congressional letter) | HASHED-PENDING-BACKUP | authorization/foreseeability — congressional oversight | `376f128e7092…` |
| `palantir-chat` | P1 | VERIFIED | what was left out | `367647c5e6a5…` |
| `palantir-defense` | P1 (company's own published statement) | LOCATOR-VERIFIED | counter-register (first-party) — the neutral-tool defense | `f48f8f114279…` |
| `palantir-letter` | P1 | VERIFIED | what the public was told: Palantir | `5ee8748a4b45…` |
| `records-suit` | P1 for the filing | VERIFIED | whether anyone can check | `30d82754b834…` |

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

