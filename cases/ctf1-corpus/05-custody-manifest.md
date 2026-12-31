# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. If this page differs from it, the index is right.

**7 items: 1 `VERIFIED`, 6 `SCREENSHOT-HELD`.** Only Endorphin can promote an item. The item added on 31 December 2026 was promoted that day, after a copy in Drive was read back (`evidence/custody-receipt-drive-2026-12-31-recheck.md`).

| Set | How it is held |
|---|---|
| The six posts | Text copied from Endorphin's screenshots. The screenshots are not in this repo. No web address was recorded, and none will be looked for |
| `february-2026-context` | The original page is outside this public repo. Its address, hash and size are in `original/manifest.json` |

**Corrected on 31 December 2026:** all six transcripts have dated notes. The earlier hashes are kept in `capture.json`.

## Privacy

- The person's name was removed from the files in June 2026 and from the branch history in August 2026. Old pull-request records on GitHub may still hold it (`docs/provenance.md`, 1 August 2026).
- **The exact words of the posts are still in `evidence/` and in the ledger.** Exact words can be searched, so the pseudonym protects the person only partly.

## Check the hashes

```bash
cd cases/ctf1-corpus/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
