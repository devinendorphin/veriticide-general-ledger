# Session 2026-12-17: Sharma declaration intake, RSP-claims check, custody to VERIFIED

Branch `claude/loving-cori-5a1r0g`. Merged into main through PR #79 (`61deaf8`) and PR #80 (`90f4361`), both on
Endorphin's instruction. Main requires a pull request (repository ruleset), so a direct push to main was
refused, and each merge went through a PR merged by API with a merge commit.

## What changed

| Commit | Change |
|---|---|
| `84cbe8b` | Two evidence stores: `docs/evidence/sharma-declaration-ri-26-cv-00944-doc-4-14/` (the uploaded declaration, hashed) and `docs/evidence/anthropic-rsp-primaries-2026-12-17/` (eight Anthropic documents and pages the declaration cites, with WARCs, plus a 404 WARC for its dead footnote-12 link). `verification-memo.md`: claims C1–C12 checked against those primaries. |
| `b49c02f` | Operator screenshot 1 (top of a Wayback copy of the ASL-3 announcement) recorded as partial. |
| `8ab4eca` | Common Crawl WARC record of the announcement, 2025-06-13, located through Common Crawl's raw index files. Payload SHA-1 recomputed and matched. Footnote 6 present; the article matches today's page word for word. |
| `dad92b3` | Operator screenshot 2 (footnotes of a Wayback copy timestamped `2025052…`): footnote 6 present in launch week. |
| `82584af`, `abb8aa8` | Drive second custodian: 26 files uploaded to `the veriticide suite/docs-evidence/capture-2026-12-17-sharma-declaration/` and read back by file ID; SHA-256, MD5 and byte count match for all 26. Receipt `docs/evidence/custody-receipt-drive-2026-12-17-sharma-declaration.{md,json}`. `abb8aa8` replaced a placeholder readback time committed in `82584af`. |
| `5f1188d` | `anthropic-rsp-primaries-2026-12-17` promoted to `VERIFIED`. |
| `18c4345` | `sharma-declaration-ri-26-cv-00944-doc-4-14` promoted to `VERIFIED` without a PACER hash comparison; the gap is recorded in its `capture.json`. |

No ledger entry and no case file were written. `ledger/ledger.md` and `cases/` are unchanged.

## How it went

1. **Upload with no words.** Endorphin uploaded the 24-page declaration (D.R.I. No. 1:26-cv-00944, Doc. 4-14,
   Exhibit 14, filed 2026-12-16). Mrinank Sharma signed it on 2026-11-12, answering the Kentucky AG's CID of
   2026-11-04. Claude read it in full, declared the analyst stake (a Claude model reading testimony against
   its maker; the same stake as ledger line 56), sorted the claims by what could test them, and held the commit
   because the repo is public.
2. **"yes, check the RSP claims and commit the capture."** Results (memo):
   - Every quote from a public document is verbatim.
   - The eight-day interval holds: RSP v2.2 took effect May 14, 2025; the announcement is dated May 22, 2025.
   - The v2.1 to v2.2 insider-scope narrowing is as described.
   - **Counter-records against the declaration:** the v2.2 changelog gives a public reason for the change
     (bears on ¶33's "without reasons"), and the announcement's footnote 6 states the insider exclusion
     (bears on ¶32).
   - **One omission:** ¶30 quotes the "minor revision" sentence without the next sentence, which states the
     prior scope.
   - **One open tension (C11):** ¶¶21–22 against the safeguards report's "effective remediations available
     for all of these".
3. **Dating footnote 6.** web.archive.org reset connections from the container. Endorphin's first screenshot
   showed only the page top. **"What about from chromium?"** Headless Chromium got a proxy 502 ("upstream
   request failed"). archive.ph and timetravel.mementoweb.org returned "Blocked by egress policy", although
   the environment reads as unrestricted. index.commoncrawl.org reset. data.commoncrawl.org answered, so
   Claude found the record through `cluster.idx` and a CDX shard, then range-fetched it, after one CloudFront
   403 and a retry. Endorphin's second screenshot showed footnote 6 in launch week.
4. **"back up both captures to Drive."** The direct Drive v3 API returned 401 (as on 2026-12-01). The
   connector's `create_file` worked. Its `download_file_content` saved the bytes to disk, which allowed a full
   hash readback, a gap the 2026-12-01 connector receipt could not close.
5. **"Promote to verified, Push, then merge to main."** Claude read this as accepting its own proposal
   (promote the primaries, hold the declaration for PACER). It promoted the primaries only and asked about the
   declaration. **"Yes promote to verified."** Declaration promoted. **"Yes, merge to main."**

## Endorphin, in their words

The session's input was mostly uploads and short instructions. Verbatim:

- "yes, check the RSP claims and commit the capture"
- "What about from chromium?"
- "back up both captures to Drive"
- "Promote to verified, Push, then merge to main."
- "Yes promote to verified."
- "Yes, merge to main"

The two screenshots are also Endorphin's: phone captures of the Wayback copy, taken to answer a check the
container could not run.

## Tensions and loose ends

- **Promotion without PACER.** Claude proposed holding the declaration until a PACER copy could be compared by
  hash. Endorphin promoted it. Claude's position after the fact: the repo's stated `VERIFIED` bar (hashed
  original, off-platform second custodian with readback, content confirmed real) is met. The PACER comparison
  is not part of that bar. The court-system markers support the "content real" leg, and the gap is written into
  `capture.json`. Claude does not hold a remaining objection.
- **Claude narrowed "Promote to verified."** The instruction named no object. Claude took it as the narrower
  of two readings, and that cost a round. The reading was stated in the same turn, not hidden.
- **The footnote-6 dating rests partly on inference.** The second screenshot's address bar is cut off at
  `2025052…`. The May 22–27 window assumes the related-news strip shows the newest posts. The memo states the
  assumption. The archive's own bytes were never pulled.
- **Claude's first read took ¶32 at face value.** The first reply listed "the announcement did not mention the
  change" as a checkable claim. Checking found footnote 6, which shows that ¶32 is accurate as worded but
  leaves out a disclosure on the same page.
- **Errors made and fixed in session:**
  - The artifact count was first written as 15 (it is 17, later 18).
  - A placeholder `"readback_at": "…22:2xZ"` was committed (`82584af`) and fixed in `abb8aa8`.
  - The search summary's "discrepancies" about the departure date were not real; the declaration is
    internally consistent (team lead until May 2025, resigned February 2026). This was not carried into any file.
- **Developer symmetry.** The checker shows the same four pre-existing failures. This session added no dated
  `docs/*.md`; the memo is in `docs/evidence/`, which the checker does not scan. Here the subject *is* the
  developer, so the check runs inverted: the memo applies the omission test to Anthropic's announcement and
  updates page as well as to the declaration (R3 mirror stated in the memo).
- **Not done:**
  - No ledger entry. The declaration is a Cluster 2 candidate; classifications and moves were not assigned,
    and their definitions in `docs/` were not read this session.
  - Hub ATLAS and GLOSSARY were not checked.
  - The hub was not pulled, so no working-agreement edit is proposed.

## Hub contradictions

None found; the hub was not read this session.
