# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**19 items: 17 `VERIFIED`, 2 `HASHED-PENDING-BACKUP`.** Only Endorphin can promote an item. All but one of the items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| The eight June items | June 2026; captured again on 2 July 2026 | Seven have an Internet Archive copy and a receipt in the Drive folder. `post-takeover-bot-persistence` does not |
| The ten new items, and `appeal-notice` | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

**`VERIFIED` means that the saved original is authentic and backed up. It does not mean that the packet read it correctly.** `musk-bot-purge-verdict-2024` was `VERIFIED` while its reading was wrong.

**Corrected on 31 December 2026:** all eight June transcripts. Each correction is dated, and the earlier hash is kept in `capture.json`. The original captures did not change.

## Known limits

- Pages on `x.com` load by script, so saved copies of posts may hold only an empty page. The posts are quoted from news reports and from the Commission's decision.
- The Drive receipts are in `evidence/custody-receipt.md` and `evidence/custody-receipt-drive.md`.

## Captures that failed on 31 December 2026

| What | Result |
|---|---|
| Social Media Today; Cybernews; Forbes; X's transparency site | Refused (403) |
| Two Justice Department releases | A blank page |

## Check the hashes

```bash
cd cases/x-bot-swarm/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
