# Evidence for this packet

`custody-index.md` governs custody. Two of the six items are shared ledger stores in `docs/evidence/`. They are read in place and are not
copied here, because a second copy could drift from the first.

The claim-by-claim check of the declaration against Anthropic's own documents (C1–C12) is
`../../../docs/evidence/anthropic-rsp-primaries-2026-12-17/verification-memo.md`.

**This packet's four items** were captured 2026-12-30 and, for `later-reading-2025-11`, 2026-12-31. The page bytes are third-party content and are not in the public repo. The repo holds their
hashes, sizes, URLs and the passages relied on.

```bash
python3 build-custody-index.py
for d in */; do (cd "$d" && sha256sum -c sha256.txt); done
```

**Correction to the shared store, 2026-12-30.** The memo's C8 says the address in the declaration's footnote 12 returned 404. The capture had mistyped it (`…07e46` for `…07c46`). The
address as printed in the declaration works. It serves Anthropic's official v2.2 redline, now held here.

**Failed captures, 2026-12-30.** CourtListener returned 403 (site) and 401 (API). The Rhode Island Attorney General's site returned 403. The X originals of the
May 2025 thread returned 403. greaterwrong.com reset the connection.
