# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**15 items: 7 `VERIFIED`, 8 `LOCATOR-VERIFIED`.** Only Endorphin can promote an item. The items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| The eight June items | 29 June 2026, from web search | None held. They have addresses and hashed transcripts |
| The seven new items | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

**Corrected on 31 December 2026:** all eight June transcripts. Each correction is dated, and the earlier hash is kept in `capture.json`.

**Matching.** Quotes from the Federal Register were checked with line breaks and hyphens removed, because its pages are set in three columns.

## Captures that failed

| What | Result |
|---|---|
| The New York Times, 24 May 2026 | Refused (403) |
| CNBC on Trump Jr.'s exit, the April letter and the January withdrawal | Refused (403) |
| Ropes & Gray; The Hill | Refused (403) |

## Check the hashes

```bash
cd cases/prediction-markets/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
