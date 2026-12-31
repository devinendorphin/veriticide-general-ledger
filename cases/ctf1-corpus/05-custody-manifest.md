# CUSTODY MANIFEST

`evidence/custody-index.md` is the authority. If this page differs from it, the index is right.

**7 items: 1 `VERIFIED`, 6 `SCREENSHOT-HELD`.** Six are post records, copied from Endorphin's screenshots. The screenshots are not in this repo. No web address was recorded, and none will be looked for. The seventh, `february-2026-context`, is about the news at the time.

## Privacy

- The person's name was removed from the files in June 2026 and from the branch history in August 2026. Old pull-request records on GitHub may still hold it (`docs/provenance.md`, 1 August 2026).
- **Exact words from the posts are still in `evidence/`, in the ledger, and in four documents from October 2026:** two reader files in `docs/handoffs/`, and two reviews in `docs/`. Exact words can be searched, so the pseudonym protects the person only partly.
- **Outside readers no longer get them.** The script that builds their files leaves this folder's evidence out. The file sent for Round 4 did contain them.
- **Deleting a file does not delete its history.** Older versions stay in this public repo's history unless that is rewritten too.

## Check the hashes

```bash
cd cases/ctf1-corpus/evidence
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
python3 build-custody-index.py
```
