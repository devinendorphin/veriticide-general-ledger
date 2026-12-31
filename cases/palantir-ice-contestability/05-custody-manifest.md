# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**22 items: 15 `VERIFIED`, 6 `HASHED-PENDING-BACKUP`, 1 `LOCATOR-VERIFIED`.** Only Endorphin can promote an item. The items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| The ten June items | 30 June 2026 | Not in this repo. Each `original/manifest.json` has the hashes. `palantir-defense` has no original, because its page blocks capture |
| The other twelve | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

`VERIFIED` means that the saved copy is real and is backed up elsewhere. It does not mean that the packet read it correctly. Two of the three verified items (`contestability`, `contract`) carry corrections.

**Corrected on 31 December 2026:** all ten June transcripts. Each correction is dated, and the earlier hash is kept in `capture.json`. No original changed.

## Captures that failed

| What | Result |
|---|---|
| Palantir's January 2026 post | Refused (403). Palantir's later letter is held |
| The auditors' report GAO-27-108684 | Refused (403). A news report is held |
| Oregon hearing transcripts | Not available from the public archive |
| A shareholder filing at the SEC | Refused (403). Not relied on |

## Check the hashes

```bash
cd cases/palantir-ice-contestability/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```

**Transcripts corrected on 31 December 2026, after the outside read:** `dhs-ai-list`, `palantir-letter`, `palantir-chat` and `ice-declarations`. The originals did not change. The earlier hashes are in `capture.json`. The June items carry their notes at the top.
