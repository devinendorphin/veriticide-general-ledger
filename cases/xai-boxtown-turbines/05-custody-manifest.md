# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**20 items: 18 `VERIFIED`, 2 `HASHED-PENDING-BACKUP`.** Only Endorphin can promote an item. `federal-turbine-rules` was added after an outside read and promoted the same day (`evidence/custody-receipt-drive-2026-12-31-outside-read-4.md`). The items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| Nine of the June items | 30 June 2026 | An Internet Archive copy, and a receipt in the Drive folder |
| `selc-letter-2024-08`, `selc-letter-2025-04` | 30 June 2026; downloaded again in December | No Internet Archive copy was found in June |
| The eight new items | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

**`VERIFIED` means that the saved original is authentic and backed up. It does not mean that the packet read it correctly.** `epa-action` was `VERIFIED` while it was about another site.

**Corrected on 31 December 2026:** all eleven June transcripts. Each correction is dated, and the earlier hash is kept in `capture.json`. The original captures did not change.

**Corrected again on 31 December 2026, after an outside read:** `county-epa-letters-2024`, `air-studies-both-ways`, `selc-letter-2025-04`, `permit-appeal-p1`, `turbine-counts-and-claims` and `southaven-separate-site`.

## Known limits

- The county and EPA letters and the permit are scanned pages. Their quotes were read by eye and are marked so.
- The records name public employees. This packet gives their offices instead, except for the health director who signed the letters.
- An older page of this file said both "11 of 11" and "6 of 6" for the same set. The index was right.

## Captures that failed on 31 December 2026

| What | Result |
|---|---|
| CNBC, WREG and Mississippi Today | Refused (403) |
| A public copy of the opinion of 30 October 2026 | Refused (429) |

## Check the hashes

```bash
cd cases/xai-boxtown-turbines/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
