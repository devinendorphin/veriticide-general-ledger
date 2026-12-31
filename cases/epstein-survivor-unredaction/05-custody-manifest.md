# CUSTODY MANIFEST: DOJ AND THE NAMES OF EPSTEIN'S VICTIMS

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**15 items: 11 `VERIFIED`, 4 `HASHED-PENDING-BACKUP`.** Only Endorphin can promote an item. The items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md` and `-outside-read-2.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| `victim-info-exposed`, `redaction-asymmetry`, `technical-error-framing`, `survivors-lawsuit` | 29 June 2026, with `capture.sh` | Not in this repo. Each `original/manifest.json` has the hashes. Seven copies are at archive.org |
| `doj-letter-and-protocol-2026-01` | 31 December 2026, after the outside read | The same |
| The other ten | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

**Corrected on 31 December 2026:** all four June transcripts. Each correction is dated, and the earlier hash is kept in `capture.json`. No original changed.

## By design, not held

The released files. A search of them could turn up a name that should not be there. Some of the news pages and court papers held outside the repo name women who chose to speak publicly. The transcripts here do not.

## Captures that failed

| What | Result |
|---|---|
| Axios and Forbes on *Phang v. Blanche* | Refused (403). The rulings themselves are held |
| The Hill, December 2026 | Refused (403) |
| Department letter to the court of 30 January 2026 | Refused (403). Quoted in counsel's letter |
| Text of the second transparency law as enacted | Not yet posted (404). The bill as introduced was read |

## Check the hashes

```bash
cd cases/epstein-survivor-unredaction/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
