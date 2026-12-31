# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. If this page differs from it, the index is right.

**1 item, `VERIFIED`:** `february-2026-context`, about the news at the time.

**Deleted on 31 December 2026 by Endorphin's decision ("Yes please", in answer to a question about deleting the six records and the quotes):** six post records, copied from Endorphin's screenshots. The screenshots were never in this repo's current files. No web address was recorded, and none will be looked for.

## Privacy

- The person's name was removed from the files in June 2026 and from the branch history in August 2026. Old pull-request records on GitHub may still hold it (`docs/provenance.md`, 1 August 2026).
- **The words of the six posts are gone from the current files.** The ledger and two October 2026 reader files still quote other posts by the same person, which were kept at the time as evidence in the person's favor or as neutral. Those can still be searched.
- **The history still holds everything that was deleted.** Only rewriting this repo's history would remove it there, and GitHub's old pull-request records would still keep it.

## Check the hashes

```bash
cd cases/ctf1-corpus/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
