# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 14 · **States:** HASHED-PENDING-BACKUP 14

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `doj-court-letters` | P1 | HASHED-PENDING-BACKUP | A / C | `5e85009a432c…` |
| `doj-public-statements` | P1 / P2 | HASHED-PENDING-BACKUP | B / C | `3486d2600dfb…` |
| `mens-names-restored` | S1 on P1 | HASHED-PENDING-BACKUP | B | `2306b4663a73…` |
| `phang-v-blanche` | P1 | HASHED-PENDING-BACKUP | B | `50141c6c56e8…` |
| `privacy-act-ruling` | P1 | HASHED-PENDING-BACKUP | A / D | `a94568f4ca08…` |
| `redaction-asymmetry` | S1 (CNN) on P1 conduct | HASHED-PENDING-BACKUP | Redaction Inversion — load-bearing (II(2)(d)) | `ab7c178838d8…` |
| `reuters-harassment` | S1 | HASHED-PENDING-BACKUP | D | `9336bd6606a7…` |
| `sdny-class-action` | S1 on P1 (complaint not held) | HASHED-PENDING-BACKUP | A | `e58fe2b5b7c5…` |
| `survivors-lawsuit` | S1 on P1 court filing | HASHED-PENDING-BACKUP | realized harm (Tier 3) + inversion (Move 3 / DARVO) | `8f457cddf131…` |
| `technical-error-framing` | S1 (PBS/CBC) on P2 govt characterization | HASHED-PENDING-BACKUP | Move 5 — euphemism | `4af1274cc8ad…` |
| `transparency-act` | P1 | HASHED-PENDING-BACKUP | the rule | `a5c5a55f8d14…` |
| `victim-info-exposed` | S1 (multiple outlets) on P1 (DOJ releases) | HASHED-PENDING-BACKUP | II(2)(d) — predicate exposure | `5fc0815fe614…` |
| `victims-counsel-letter` | P1 (court filing); counsel's account | HASHED-PENDING-BACKUP | A | `b4ce7a2dcc02…` |
| `watchdog-reviews` | P1 | HASHED-PENDING-BACKUP | C | `c88e02f5f1c2…` |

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
# from cases/epstein-survivor-unredaction/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

