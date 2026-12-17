# CUSTODY RECEIPT: Sharma declaration and cited Anthropic primaries · Drive second custodian · 2026-12-17

> **Later the same day:** on the operator's instruction ("Promote to verified"), `anthropic-rsp-primaries-2026-12-17`
> was promoted to `VERIFIED` on the basis of this receipt (see its `capture.json`). On a second instruction ("Yes promote
> to verified"), `sharma-declaration-ri-26-cv-00944-doc-4-14` was also promoted, without a PACER hash comparison;
> its `capture.json` records that gap. The paragraph below is kept as the state at the time of the receipt.

*Off-platform copy of two captures. Per-file sha256, md5, sizes, and Drive file and folder ids are in
`custody-receipt-drive-2026-12-17-sharma-declaration.json`.*

- **Operator instruction (2026-12-17):** "back up both captures to Drive"
- **Drive folder:** `the veriticide suite/docs-evidence/capture-2026-12-17-sharma-declaration/` (folder id
  `1kqYiHDgh-E3QijIDn0Zbyk8ilfSSxw0p`), one subfolder per item.
- **Files:** 26 · **uploaded:** 26 · **read back and matched:** 26 (SHA-256, MD5, byte count)

| Item | Files | Matched |
|---|---|---|
| `sharma-declaration-ri-26-cv-00944-doc-4-14` (`original/`) | 3 | 3 |
| `anthropic-rsp-primaries-2026-12-17` (`original/`) | 20 | 20 |
| `anthropic-rsp-primaries-2026-12-17` (`operator-screenshots/`) | 3 | 3 |

**Method.**
- *Upload:* the Google Drive connector's `create_file`, one call per file. Each call referenced the local file by
  its sha256, with conversion to Google formats disabled.
- *Readback:* each file was downloaded back from Drive by file ID with `download_file_content`. SHA-256, MD5 and
  length were computed from the downloaded bytes and compared with the local originals.
- *Direct API:* the Drive v3 API returned HTTP 401 from this session, as it did on 2026-12-01.
- No file exceeded the connector's per-call limit.

**Custody state is unchanged by this receipt.** Both items remain `HASHED-PENDING-BACKUP`. Promotion to
`VERIFIED` is a separate, logged decision. A point for that decision on the declaration: its bytes came from the
operator's upload, not from PACER. Press reports corroborate that the filing exists, not that these are its
bytes. See its `capture.json`.
