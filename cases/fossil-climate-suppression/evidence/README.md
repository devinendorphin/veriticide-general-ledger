# Evidence for this packet

`custody-index.md` governs custody. Each item folder has a `transcript.md` (the passages relied on), a `capture.json`, and `original/manifest.json` with the address, hash and size of every captured file.

```bash
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

Every quotation in the transcripts was machine-checked against the captured text on 2026-12-30, except those marked as read by eye from a page image.

**Failed captures, 2026-12-30.** Exxon's own response page, science.org and DocumentCloud refused the request.
