# CANONICAL CUSTODY INDEX — CTF-1 correction

*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — regenerate, do not hand-edit.*

> **This index governs** custody state. **The charge is withdrawn.** See `../README.md`.

**Generated:** 2026-12-31 · **Items:** 1 · **States:** VERIFIED 1

| Item | Custody | sha256(transcript) |
|---|---|---|
| `february-2026-context` | VERIFIED | `d66dfa104e0c…` |

Six post records were deleted on 31 December 2026 by Endorphin's decision. See `../05-custody-manifest.md`.

## Regenerate

```bash
# from cases/ctf1-corpus/evidence/
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

