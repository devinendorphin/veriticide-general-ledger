# CANONICAL CUSTODY INDEX — CTF-1 corpus packet

*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — regenerate, do not hand-edit.*

> **This index governs** custody state. **ACCOUNT-LEVEL VERDICT: DECLINED** (high-variance account).
> This packet records *acts* (specimens), not the account. See `../00-charge-theory.md`.

**Generated:** 2026-12-31 · **Items:** 7 · **States:** SCREENSHOT-HELD 6, HASHED-PENDING-BACKUP 1

| Item | Class | Register | Reach | Custody | sha256(transcript) |
|---|---|---|---|---|---|
| `agp-breakcore-narrow` | SPECIMEN-narrow | medical-pathologizing (vocab-normalization; affirmative frame) | 3.1K views | SCREENSHOT-HELD | `2f27955a764d…` |
| `eating-children-conspiracy` | SPECIMEN | Satanic-panic/conspiracy | 252K views (highest in corpus) | SCREENSHOT-HELD | `efde15dfd3f6…` |
| `epidemic-homely-girls` | SPECIMEN | medical-pathologizing | 12.8K views | SCREENSHOT-HELD | `2bf4c620f85e…` |
| `february-2026-context` |  |  |  | HASHED-PENDING-BACKUP | `27c88aaf48dc…` |
| `grooming-vindication` | SPECIMEN | grooming/conspiracy | 60.6K views | SCREENSHOT-HELD | `890b89d8d4dd…` |
| `shoujo-maxx-chemical-castration` | SPECIMEN | medical-pathologizing | engagement not captured | SCREENSHOT-HELD | `3f0a73b43f20…` |
| `trans-muslims-death-threats` | SPECIMEN | negative-equivalence | 414 views | SCREENSHOT-HELD | `3ca039aa83b2…` |

## Custody states

- **SCREENSHOT-HELD** — verbatim text preserved as a hashed transcript from an operator-supplied screenshot; **no canonical URL and no original-form web bytes**. This corpus cannot reach VERIFIED without locating canonical tweet URLs (deliberately not pursued — private individual; corpus deprioritized/not load-bearing in the ledger).
- **LOCATOR-VERIFIED / VERIFIED** — not applicable to this packet (no URLs captured).

## Not in this evidence store

Counter-evidence (5), the NULL/SINCERE-UNBOUNDED entries, the algorithm meta-post, and the
operator's own replies are in the ledger (Cluster 3), not here as separate
evidence folders. **No charge rests on any item (31 December 2026).**

## Regenerate

```bash
# from cases/ctf1-corpus/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

