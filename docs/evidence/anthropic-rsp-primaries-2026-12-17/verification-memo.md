# Verification memo: the declaration's claims about Anthropic's published documents

**Subject document:** Declaration of Mrinank Sharma in response to the Kentucky Attorney General's CID of
2026-11-04, executed 2026-11-12, filed 2026-12-16 as Exhibit 14 (Doc. 4-14), D.R.I. No. 1:26-cv-00944
(capture: `../sharma-declaration-ri-26-cv-00944-doc-4-14/`).
**Primaries checked:** `original/` in this directory, captured 2026-12-17 from the URLs the declaration
cites (manifest: `original/manifest.json`).
**Scope:** only the declaration's claims about what Anthropic's *public* documents say, and their dates. The
declaration's first-hand testimony, and the internal documents it quotes, cannot be tested against the public
record. They are listed at the end with who holds the missing evidence.
**Operator instruction (2026-12-17):** "yes, check the RSP claims and commit the capture"

## Analyst stake

The analyst is a Claude model built by Anthropic, the subject of the declaration. Paragraphs 20–23 concern
safeguards on a Claude model. This is the same stake declared for Cluster 2 (`ledger/ledger.md`, line 56). The
pull runs in two directions (ledger line 68): toward deferring to the maker, and toward over-correcting to
look independent. The check against both used here: each claim is tested against the bytes, and anything the
bytes don't settle is marked untested rather than resolved by judgment.

**Mirror (R3).** Two tests are applied to the declaration: does each quote match its source verbatim, and
does each quote leave out material that changes its reading? The same omission test is applied to Anthropic's
launch announcement (C7) and to its updates page (C5).

## Method

Each PDF was converted with `pdftotext -layout`. Text-layer artifacts (bidirectional control characters,
split letters such as "I f", hyphenated line breaks) were normalized before searching phrases. HTML was
converted to text with a parser that drops scripts and styles. A quote counts as verbatim if the full quoted
string occurs in the source after normalization.

## Claims

| # | ¶ | Declaration's claim | Source checked | Result |
|---|---|---|---|---|
| C1 | 7 | ASL-3 mitigations are "designed to limit the risk of Claude being misused specifically for the development or acquisition of chemical, biological, radiological, and nuclear (CBRN) weapons" | activating-asl3-protections page | **Holds**, verbatim. |
| C2 | 11 | Anthropic describes itself as a "safety-first company" | careers page | **Holds**: "As a safety-first company, we believe that building reliable, trustworthy, and secure systems is our collective responsibility". |
| C3 | 18 | RSP 2.2 requires showing that threat actors "are highly unlikely to be able to consistently elicit information from any generally accessible systems that greatly increases their ability to cause catastrophic harm relative to other available tools", and that measures are "robust to persistent attempts to misuse the capability in question" | RSP v2.2 (also v2.1 and the safeguards report) | **Holds**, verbatim in both RSP versions. |
| C4 | 25 | The final ASL-3 deployment safeguards report defined the standard as "implement significant obstacles to these most likely paths to harm" | ASL-3 Deployment Safeguards Report (May 2025) | **Holds**, verbatim. The report presents this as its own interpretation: "We believe this is an appropriate way to interpret the ASL-3 Deployment Standard." See C10. |
| C5 | 28 | RSP 2.1 stated: "We will implement robust insider risk controls to mitigate most insider risk, but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3. We are committed to further enhancing these protections as a part of our ASL-4 preparations." | RSP v2.1 (effective March 31, 2025), footnote 11 | **Holds**, verbatim. |
| C6 | 29 | About eight days before Opus 4's release, the requirement narrowed from "most insider risks" to "basic" insider risk. "Sophisticated" insiders (those with persistent access) and state-compromised insiders were excluded | RSP v2.2 footnote 11; v2.2 cover date; announcement date | **Holds as to text and dates.** v2.2 is "Effective May 14, 2025". The announcement is "Published May 22, 2025": eight days. v2.2 footnote 11 reads: "We will implement robust controls to mitigate basic insider risk, but consider mitigating risks from sophisticated or state-compromised insiders to be out of scope for ASL-3. We define 'basic insider risk' as risk from an insider who does not have persistent or time-limited access to systems that process model weights. We define 'sophisticated insider risk' as risk from an insider who has persistent access or can request time-limited access to systems that process model weights." The declaration calls the change "weakened"; it marks that as its own opinion ("in my opinion"). The texts show a narrowing of scope. Whether protection weakened in practice is not testable from these documents. |
| C7 | 30 | The updates page announced the change as: "Version 2.2 implements a minor revision, amending a footnote to exclude both sophisticated insiders and state-compromised insiders from the scope of the ASL-3 Security Standard." | responsible-scaling-policy page | **Holds, verbatim, with an omission.** The page's next two sentences are: "Previously, only 'highly sophisticated state-compromised insiders' were explicitly excluded. For more details, please see the changelog appended to the policy." The declaration quotes neither sentence. It also does not quote the changelog, which gives a stated reason (C9). |
| C8 | 31 | RSP 2.1 and 2.2 both state "If, after the evaluations above, we determine that we have met the ASL-3 Required Safeguards, then we may proceed with deploying and training models above the Capability Threshold …" | RSP v2.1; RSP v2.2 §4.3 | **Holds**, verbatim in both. The declaration's footnote 12 URL returned HTTP 404 on 2026-12-17 (`original/www-cdn.anthropic.com_declaration-fn12-404.warc.gz`). The Internet Archive availability API lists no snapshot of it. The claim was checked against the v2.1 and v2.2 PDFs at the URLs in the declaration's footnotes 10 and 5/8. **[Corrected 2026-12-30: the 404 was this capture's error. It requested `…07e46.pdf`; the declaration prints `…07c46.pdf`, which works and serves Anthropic's official v2.2 redline. Held in `cases/anthropic-asl3-narrowing/evidence/anthropic-launch-documents-2025-05/`.]** |
| C9 | 32–33 | The launch announcement "did not mention that the required security standards had been changed shortly before launch". ¶33: "If a safety commitment can be rewritten days before it takes effect, without reasons and accountability, it does not function as a commitment." | activating-asl3-protections page; RSP v2.2 changelog | **¶32 holds as to the page captured 2026-12-17.** It does not mention RSP 2.2 or the change. **Counter-record:** the same page states the exclusion now in force. Footnote 6: "Nation-state threats (other than those using non-novel attack chains) and sophisticated insider risk are out of the scope of the ASL-3 Standard." The body says: "we will continue improving … mitigations against more sophisticated insider threats". **Counter-record to ¶33's "without reasons":** the v2.2 changelog (dated May 14, 2025) gives a public reason: "The model capabilities and threat models corresponding with the ASL-3 Security Standard do not warrant protection against either group: the CBRN-3 threat models entail large numbers of users having access to unguarded models (which is more likely to occur through a universal jailbreak than via model theft), and the relatively small number of employees who might be capable of model theft does not significantly affect the risk level. For AI R&D-4, the threat models generally do not depend on model weight theft and instead entail AI systems engaging in autonomous internal sabotage." **Untested:** whether footnote 6 was on the page at publication on May 22, 2025. A Wayback snapshot exists (20250524012531), but web.archive.org reset the connection from this container on three attempts. The operator's phone screenshot of 2026-12-17 (`operator-screenshots/wayback-activating-asl3-top-2026-12-17.jpg`) shows the top of a Wayback copy. Its URL is cut off at `web.archive.org/web/2025052…`, so the exact timestamp isn't visible. The copy is dated "May 22, 2025", and its opening paragraph matches the live page word for word, which bears on ¶32's quote and C1. It does not show the footnotes. **Third-party copy, 2025-06-13:** Common Crawl captured the page at 2025-06-13T22:51:13Z (WARC record `original/commoncrawl_CC-MAIN-2025-26_activating-asl3-protections_20250613225113.warc.gz`; HTTP 200). Its payload SHA-1 (`NQP6JJ7AEIOR6364JCLUZRNAUS2MKEYG`) was recomputed and matches Common Crawl's index. That copy carries footnote 6 word for word, and the article text, from "We have activated" through footnote 6, matches the 2026-12-17 page word for word. Only page chrome and footnote numbering style ("6" vs "06") differ. So the insider exclusion was public on that page no later than 22 days after launch, and the article has not changed since. **Launch week, operator screenshot (2026-12-17):** `operator-screenshots/wayback-activating-asl3-footnotes-2026-12-17.jpg` shows the bottom of a Wayback copy. Its URL is again cut off at `web.archive.org/web/2025052…`, so the copy dates from May 20–29, 2025. Footnote 6 is present, worded as above. Its related-news strip lists "Introducing Claude 4" (May 22, 2025), a bug bounty post (May 14, 2025) and a web search API post (May 07, 2025). The 2025-06-13 Common Crawl copy's strip lists posts of Jun 07, Jun 06 and May 28, 2025. *Inference (assumes the strip shows the newest posts):* this copy predates the May 28 post. With the page's own publication date, that places it between May 22 and May 27, 2025. **Grade of this point:** an operator screenshot, not archive bytes; no hash from the Internet Archive was compared. Pulling the Wayback copy as bytes would raise it to the grade of the Common Crawl record. **Result:** the insider exclusion was on the launch announcement during launch week, and it is on the page today. Whether it was there at the minute of publication is not separately shown. |
| C10 | 27, 36 | "We did not communicate the reduction in our standard internally or externally" (¶27). ¶36: it was not "communicated adequately, either inside the company or outside the company, that the bar was weakened" | ASL-3 Deployment Safeguards Report | **Partly bounded.** The public report discloses that it uses an interpretation of the standard (C4). It also says: "our operationalization of the ASL-3 Deployment Standard does not require us to achieve strong assurance against these possibilities, but we recognize uncertainty in our judgment". The report gives no earlier numeric target. So the public record shows that an interpretive choice was disclosed. It does not show that a move from an earlier target (100–1000x, then 4x; ¶25) was disclosed. ¶27's narrower claim, that the *reduction* was not communicated, is not contradicted by anything captured. |
| C11 | 21–22 | A jailbreak found near launch "substantially reduced model capabilities". The fix needed "several weeks". Leadership released "without the fix" and planned improvements after launch | ASL-3 Deployment Safeguards Report | **Not settled by the public record; a point of tension to put to disclosure.** The report says: "even successful jailbreaks can substantially degrade model capabilities. Our bug bounty and other red-teaming have revealed a small number of potentially effective jailbreaks; we have effective remediations available for all of these." Rival readings: (a) "available" meant designed but not deployed at launch, which fits ¶21–22; (b) the jailbreak in ¶21 is not among those the report counts; (c) the report's statement was inaccurate when published. What would separate them: the dated record of which remediations were deployed at launch, against which jailbreaks. Anthropic holds that record. |
| C12 | fn 7, 15 | RSP 3.0 text, quoted at length; RSP 3.0 "removed Anthropic's unilateral ambitious safety commitments" | RSP v3.0 (effective February 24, 2026) | **The quote holds**, verbatim, from "This approach represents a change from our previous RSP" through "But we cannot commit to following them unilaterally." The characterization "removed" is the declarant's. RSP 3.0 says it separates company plans "which we expect to achieve regardless of what any other company does" from "more ambitious industry-wide recommendations" that it "cannot commit to following … unilaterally". |

## Summary

- **Quotes:** every public-document quote checked (C1–C8, C12) is verbatim in Anthropic's own documents at
  the URLs the declaration cites, apart from one dead link (C8).
- **Dates:** the eight-day interval (C6) holds on Anthropic's own dates.
- **Two counter-records against the declaration:**
  - Anthropic gave a public reason for the insider change, in the v2.2 changelog (C9). That bears against
    ¶33's "without reasons". It does not settle whether that reason was the operative one.
  - The launch announcement states the insider exclusion then in force (C9), and has since at least
    2025-06-13, as shown by an independent Common Crawl copy, and during launch week (May 22–27, 2025), per an operator screenshot of a Wayback copy. It does not say
    the exclusion was new.
- **One omission in the declaration:** it quotes the updates page's "minor revision" sentence without the
  sentence after it, which states the prior scope (C7).
- **One open tension, for disclosure:** the report's "effective remediations available" against ¶¶21–22
  (C11).

**Direction, not cause (R2).** For the security change (C6, C9), the documents fit three rival explanations:
- (a) The bar was lowered because the higher bar could not be met. This is the declarant's stated fear
  (¶¶34–35). The CEO note quoted at ¶36 points this way, but it is internal and not produced.
- (b) The threat model did not warrant the broader scope. This is the changelog's stated reason.
- (c) Both (a) and (b) were true at once.

What would separate them: the internal decision record for v2.2, and the state of ASL-3 security
compliance against the v2.1 footnote in the weeks before May 14, 2025. The declarant says he never saw a
decision document (¶24, ¶33).

## Not testable against the public record

The following rest on the declarant's first-hand account or on documents Anthropic holds. They are untested
here, not rejected:
- ¶15: the senior leader's document ("safe enough ethos … can't work as a unilateral approach").
- ¶16: the private discussion.
- ¶¶21–24: launch-time decisions; the Google Docs threads.
- ¶25: the 100–1000x and 4x figures.
- ¶34: the Google Docs discussion of the security bar.
- ¶36: the CEO's internal note.
- ¶38: the Slack quotes.
- ¶¶43, 45–46: concerns raised, and the response.
- ¶23: the later government-partner jailbreak. This is the declarant's "understanding", and he does not name
  the partner.

**Who controls the missing evidence:** Anthropic, for all of the above except ¶23, which the unnamed
government partner may also hold. At step one, this is a basis for preservation and production demands,
not for any finding.

## Custody of the primaries

`VERIFIED` (2026-12-17, operator-authorized; `capture.json` governs). The original bytes and WARCs are
hashed in `original/manifest.json`. All files are held in the operator's Google Drive, read back with matching
hashes (`../custody-receipt-drive-2026-12-17-sharma-declaration.json`). The operator screenshots keep their
own grade: screenshots, not archive bytes. The HTML pages are live pages captured on 2026-12-17, not
publication-date copies. The PDFs carry their own effective dates; nothing captured shows whether they were
revised after those dates.
