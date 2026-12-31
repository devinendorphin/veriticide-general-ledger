# CANONICAL CUSTODY INDEX

*The single source of truth for the custody state and grade of every evidence item.*
*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — do not hand-edit; regenerate.*

> **This index governs.** Where any other file (charge theory, evidence matrix, source
> bundle, custody manifest) shows a custody state that conflicts with this table, **this
> table is authoritative.** Per-row custody marks elsewhere are indicative/historical.

**Generated:** 2026-12-31 · **Items:** 24 · **States:** HASHED-PENDING-BACKUP 24

| Item | Grade | Custody | Track | sha256(transcript) |
|---|---|---|---|---|
| `ap-sanctions-operational-effects` | S1 (AP via PBS; interested/anonymous sources flagged) | HASHED-PENDING-BACKUP | A / C | `9abb091da7b1…` |
| `assembly-resolution-2026-12` | S1 (Reuters, carried by SRN News) | HASHED-PENDING-BACKUP | C | `2bb2b30bd334…` |
| `civil-society-record` | S1-advocacy (interested parties) | HASHED-PENDING-BACKUP | C | `66e2bf3c553d…` |
| `eo-14203` | P1 (White House) | HASHED-PENDING-BACKUP | B | `ae695ad30270…` |
| `icc-institution-response` | P1 (ICC; interested party) | HASHED-PENDING-BACKUP | D / C | `d0d14278d0bc…` |
| `icc-israel-jurisdiction-2025` | P1 (court records); interested | HASHED-PENDING-BACKUP | counter / C | `6c87930fc838…` |
| `icc-non-ally-docket` | P1 (ICC) | HASHED-PENDING-BACKUP | C | `6b97dc0b88c9…` |
| `icc-palestine-warrants-2024` | P1 (ICC press release; decisions not captured) | HASHED-PENDING-BACKUP | C | `7408d390fff2…` |
| `khan-removal-2026` | S1 (JURIST; Al Jazeera) — counter-evidence | HASHED-PENDING-BACKUP | counter / C | `72719cd5d057…` |
| `microsoft-correction-2026` | S1 (The Register), quoting Microsoft on the record | HASHED-PENDING-BACKUP | A / C | `4423b4e5dd57…` |
| `ngo-icc-submissions` | P1 (the organisations' own releases); interested | HASHED-PENDING-BACKUP | D | `1be493b2245c…` |
| `ofac-licences-2026-10-09` | P1 (U.S. Treasury) | HASHED-PENDING-BACKUP | A / counter | `528be5802719…` |
| `rome-statute-text` | P1 (ICC-hosted PDF) | HASHED-PENDING-BACKUP | reference | `1e8c73eb6f51…` |
| `s-res-546` | P1 (U.S. Senate) | HASHED-PENDING-BACKUP | B | `f9b3d86d0c6b…` |
| `senators-letter-2024` | P1 text as reprinted by the Council on Foreign Relations (S1 for the reprint); date S1 | HASHED-PENDING-BACKUP | B | `07fdfde14736…` |
| `state-albanese-designation` | P1 (State Dept) | HASHED-PENDING-BACKUP | D | `b5a42ecf6319…` |
| `state-icc-campaign-launch` | P1 (State Media Note, U.S. Mission mirror) + S1 (Al Jazeera, video quotes) | HASHED-PENDING-BACKUP | A / B / C | `c249c774441d…` |
| `state-icc-designation-chain` | P1 (State Dept, four releases) | HASHED-PENDING-BACKUP | A / B / D | `7948107ebd78…` |
| `state-icc-institution-designation` | P1 (State Dept press statement + fact sheet + index) | HASHED-PENDING-BACKUP | A / B | `666096c38ba4…` |
| `state-june-2025-fact-sheet` | P1 text as reprinted (S1 for the reprints) | HASHED-PENDING-BACKUP | A / D | `4e0fc49e1715…` |
| `state-palestinian-ngo-designations` | P1 (State Dept) | HASHED-PENDING-BACKUP | D | `d68b36889164…` |
| `un-and-states-reaction` | P1-reported (UN News) + S1 | HASHED-PENDING-BACKUP | C / D | `2b0cb4471f49…` |
| `us-court-opinions` | P1 (court records) + P1-pleaded for the judges' complaint | HASHED-PENDING-BACKUP | D / F / counter | `9577b4905bc5…` |
| `us-court-rulings-eo14203` | S1 (party-interest flagged; opinions P1 owed) | HASHED-PENDING-BACKUP | D / F | `632ebc52ca69…` |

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
# from cases/rubio-icc-dismantlement/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

