# CUSTODY RECEIPT — Article IV-ter precedents · Drive second custodian · 2026-12-01

> **Superseded in part by `custody-receipt-drive-2026-12-01-readback.json` (commit `3b5c515`).** The three files
> listed below as not sent were later uploaded to their item folders, and all 36 files were downloaded from Drive
> and checked: SHA-256, MD5, and byte count match this receipt for every file. The readback closes the
> verification gap described below. This receipt is kept as the record of the first upload.

*Off-platform copy of the `original/` files of the eight IV-ter precedent captures. Per-file sha256, md5, local
and Drive-reported sizes, and Drive file ids are in `custody-receipt-drive-2026-12-01.json`.*

- **Drive folder:** `the veriticide suite/docs-evidence/capture-2026-12-01-iv-ter-precedents/` (folder id
  `1XP_GekV-h58ofo3LKmf4gJWNufT_Su7e`), one subfolder per item. `docs-evidence` is new; it sits beside
  `case-evidence` because these items live under `docs/evidence/`, not under a case.
- **Files:** 36 · **in Drive:** 33 · **size matches:** 33/33 · **not sent:** 3

| Item | In Drive | Not sent |
|---|---|---|
| `mg-law-59-us-zone-1947` | 3 of 4 | the Gazette PDF (3,370,099 bytes) |
| `za-restitution-of-land-rights-act-22-1994` | 2 of 4 | the Gazette PDF (9,485,816 bytes) and its WARC (8,540,267 bytes) |
| `za-interim-constitution-1993-s121` | 4 of 4 | — |
| `za-national-unity-reconciliation-act-34-1995` | 4 of 4 | — |
| `alexander-v-oklahoma-382-f3d-1206` | 6 of 6 | — |
| `fre-201-judicial-notice` | 4 of 4 | — |
| `frcp-37e-lost-esi` | 4 of 4 | — |
| `restatement-third-restitution-2011-locator` | 6 of 6 | — |

**Why three files were not sent.** The Google Drive connector refuses any call over 4.2 MB, which leaves about
3.1 MB for a file. The three files above are larger. Nothing was sent for them.

**Verification, and how it differs from 2026-11-18.** Each upload referenced the local file by its sha256, and
Drive's reported size matched the local size for every file sent. The 2026-11-18 receipt went further: that
upload used the Drive v3 API directly and compared each file's md5 with the md5 Drive reported. This
connector does not expose Drive's md5, and a direct Drive API call from this session was refused (HTTP 401),
so there is **no post-upload hash comparison** here. The md5 of each local file is recorded in the JSON, so
a later check against Drive's `md5Checksum` can close this gap.

**Content check.** Every item's content was confirmed real when it was captured (see each `capture.json`):
- WARC responses were HTTP 200 with the expected type, or 301 then 200 for the ALI page.
- Transcripts were taken from the captured bytes.

**Custody state is unchanged by this receipt.** No item was promoted. All eight remain
`HASHED-PENDING-BACKUP`. Whether items move to `VERIFIED` is a separate, logged decision. As of this receipt,
`mg-law-59-us-zone-1947` and `za-restitution-of-land-rights-act-22-1994` are only partly held in Drive.
