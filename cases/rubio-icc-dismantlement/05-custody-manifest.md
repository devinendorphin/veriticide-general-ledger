# CUSTODY MANIFEST: RUBIO / THE INTERNATIONAL CRIMINAL COURT

`evidence/custody-index.md` is the authority. It is built from each item's `capture.json`. If this page differs from it, the index is right.

**25 items: 10 `VERIFIED`, 15 `HASHED-PENDING-BACKUP`.** Only Endorphin can promote an item. The items added on 31 December 2026 were promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md` and `-outside-read-2.md`).

| Set | Captured | Where the original bytes are |
|---|---|---|
| 15 items | 10 October 2026, with `capture.sh` | In each item's `original/` folder, as web archive files and page bodies |
| 1 item: `state-ending-sanctions-2021` | 31 December 2026, after the outside read | The same |
| 9 items: `us-court-opinions`, `senators-letter-2024`, `state-june-2025-fact-sheet`, `ngo-icc-submissions`, `icc-israel-jurisdiction-2025`, `ofac-licences-2026-10-09`, `s-res-546`, `microsoft-correction-2026`, `assembly-resolution-2026-12` | 31 December 2026 | Outside this public repo. Each `original/manifest.json` has the address, hash and size |

**Corrected on 31 December 2026:** the analysis notes in seven of the first 15 transcripts. Each correction is dated in the transcript, and the earlier hash is kept in `capture.json`. No original changed.

## Captures that failed

| What | Result |
|---|---|
| Wayback copy of the 9 October 2026 statement | Connection reset, October 2026 |
| State Department page for the June 2025 fact sheet | Not found (404) at the expected address. Three independent copies agree |
| `perma.cc` copy of the same | Refused (403) |
| The member states' statement on withdrawals, globalsecurity.org | Payment wall (402) |

## Check the hashes

```bash
cd cases/rubio-icc-dismantlement/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```

## Privacy

The woman who accused the Prosecutor is not named in any item. No private address or contact detail is held in this repo.
