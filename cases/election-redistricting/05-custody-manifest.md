# CUSTODY MANIFEST: NORTH CAROLINA'S 2017 MAPS

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**18 items: 9 `VERIFIED`, 9 `HASHED-PENDING-BACKUP`.** Only Endorphin can promote an item. The items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| `alexander`, `callais`, `hofeller-files`, `mapmaking-instrument`, `milligan-control`, `rucho`, `rucho-record`, `shelby`, `tx-ca-2025` | 29 June 2026, with `capture.sh` | Not in this repo. Each `original/manifest.json` has the hashes |
| The other nine | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

**Corrected on 31 December 2026:** all nine June transcripts. Each correction is dated, and the earlier hash is kept in `capture.json`. No original changed.

## Captures that failed

| What | Result |
|---|---|
| NPR on the citizenship question, 30 May 2019 | Refused (403). The study itself was read |
| State court order on the Hofeller files, 23 September 2019 | Received, but it is a scan with no text. Read by eye in part and not relied on |

## Check the hashes

```bash
cd cases/election-redistricting/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
