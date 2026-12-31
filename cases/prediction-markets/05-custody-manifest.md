# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**20 items: 7 `VERIFIED`, 5 `HASHED-PENDING-BACKUP`, 8 `LOCATOR-VERIFIED`.** Only Endorphin can promote an item. The first seven items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| The eight June items | 29 June 2026, from web search | None held. They have addresses and hashed transcripts |
| The twelve new items | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

**Corrected on 31 December 2026:** all eight June transcripts. Each correction is dated, and the earlier hash is kept in `capture.json`.

**Also corrected that day, after the outside read:** `regulator-staff`, `cftc-rules`, `death-bets-act` and `vandyke-verdict`. The June transcripts now carry their notes at the top.

**Read by eye.** The last page of the order of 24 November 2025 is an image. Three quotes from it could not be matched by machine.

**Matching.** Quotes from the Federal Register were checked with line breaks and hyphens removed, because its pages are set in three columns.

## Captures that failed

| What | Result |
|---|---|
| The New York Times, 24 May 2026 | Refused (403) |
| CNBC on Trump Jr.'s exit, the April letter and the January withdrawal | Refused (403) |
| Ropes & Gray; The Hill | Refused (403) |
| The National Law Review's own site | Not used. A copy carried by NewsBreak is held |

## Check the hashes

```bash
cd cases/prediction-markets/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
