#!/usr/bin/env python3
"""Build the outside-read handoff for every case packet (2026-12-31).

Writes one file holding the prompt and all 28 cases, seven smaller files (the prompt and four
cases each), and a shorter file of all 28 for round 8. Removes the drafter's notes on its own errors, version history and earlier outside
reviews, so that they do not steer the reader. Public-repo material only.
"""
import gzip, json, pathlib, re
R = pathlib.Path(__file__).resolve().parents[1]
O = R / "docs/handoffs/outside-read-all-cases-2026-12-31"
ORDER = """doge-usaid-pepfar rubio-usaid-denial doge-unconfirmed-authority inspector-general-removals
rubio-icc-dismantlement epstein-survivor-unredaction election-redistricting gender-care-ban-drafting
palantir-ice-contestability flock-abortion-search prediction-markets x-bot-swarm
ctf1-corpus grok-owner-steering objection-ai xai-boxtown-turbines
fossil-climate-suppression hyperscaler-emissions ai-training-conscription altman-testimony-designation
anthropic-rsp-pause-removal anthropic-asl3-narrowing openai-safety-commitments anthropic-silent-safeguards
anthropic-agent-intrusions openai-agent-intrusions anthropic-internal-dissent openai-safety-dismissals""".split()
assert sorted(ORDER) == sorted(p.name for p in (R / "cases").iterdir() if p.is_dir())

# Exact drafter self-assessment passages; each must be found once, so a changed packet fails loudly.
CUT = {
 "ai-training-conscription/03-adversarial-check.md": ["\n\n**On the reader's stake and this one.** The outside reader was made by OpenAI, and wrote that OpenAI's case on naming is the strongest. This packet was drafted by a model that Anthropic made. Its last version had two errors in Anthropic's favor. The finding about Anthropic's own paper was in neither the packet nor the review."],
 "anthropic-agent-intrusions/README.md": [" **Every earlier version of this packet contained errors in Anthropic's favor** (`04`). The last one also contained errors against it."],
 "anthropic-rsp-pause-removal/README.md": [" The last version did both (see the footer)."],
 "anthropic-silent-safeguards/README.md": [" Earlier versions erred in both directions (see the footer)."],
 "anthropic-asl3-narrowing/03-adversarial-check.md": [
   """*v0.1 followed each concession with "What it leaves". An outside reader found that this took back three of the seven. The concessions below stand alone. What survives of the charge is stated once, after them.*""",
   " v0.1 missed those audits and said that no outside assessment was in the record.",
   " v0.1 answered only the two weakest of these and left out the rest."],
 "anthropic-asl3-narrowing/04-falsification-memo.md": [" v0.1 said that one record would end the whole case. That was wrong, and it was too easy on Anthropic."],
 "anthropic-asl3-narrowing/02-source-bundle.md": [", and missed by v0.1"],
}
RX = {
 "anthropic-asl3-narrowing/README.md": [r" GPT-6\.3 Astra, an OpenAI model.*?This is v0\.3\."],
 "anthropic-asl3-narrowing/03-adversarial-check.md": [r"\| 6 \| Outside review \|.*?\n", r"[^\n]*In earlier drafts of the ledger entry, seven errors favored Anthropic\.[^\n]*\n"],
}
# The operator's own account handles appear in one packet. The disclosure stays; the handles do not.
HANDLE = re.compile(r"`?@(glubose|devinendorphin)`?(\s*/\s*`?@devinendorphin`?)?")
SELF = re.compile(r"^\*\*(Reflexive check|Second reflexive check|What this pass got wrong)")

def clean(rel, t):
    for a in CUT.get(rel, []):
        assert t.count(a) == 1, (rel, a[:60], t.count(a)); t = t.replace(a, "")
    for a in RX.get(rel, []):
        t, n = re.subn(a, "", t, flags=re.S); assert n == 1, (rel, a[:60], n)
    if rel.endswith("README.md"):
        t = t.split("\n## The cold extracts")[0]
        t = re.split(r"\n---\s*\n+\*v0\.", t)[0]
    out, skip = [], False
    for l in t.splitlines():
        if SELF.match(l): skip = True
        elif l.startswith("## "): skip = False
        if not skip: out.append(l)
    t = "\n".join(out)
    t = t.replace("the operator-`@glubose` companion", "the operator's companion").replace("posts as @glubose; the", "posts in the corpus too; the")
    t = HANDLE.sub("the operator's account", t).replace("the operator's account (the operator; see", "the operator's account (see")
    t = re.sub(r"`?/mnt/data/(\d+\.jpg)`?", r"\1", t)
    t = re.sub(r"\*Transcript of the passages relied on\..*?sizes\.\*\n", "", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()

def demote(t): return re.sub(r"^(#+) ", lambda m: "#" * min(6, len(m[1]) + 3) + " ", t, flags=re.M)

def urls(folder):
    """Source addresses of a shared evidence folder: from its manifest, or from its WARC records."""
    out = []
    for name, a in json.loads((folder / "original/manifest.json").read_text())["artifacts"].items():
        if a.get("source_url"): out.append((a.get("description", name), a["source_url"]))
    for w in sorted((folder / "original").glob("*.warc.gz")) if not out else []:
        m = re.search(rb"WARC-Type: response.*?WARC-Target-URI: <?([^\s>]+)", gzip.open(w).read(), re.S)
        if m: out.append((w.name.removesuffix(".warc.gz"), m[1].decode()))
    return out

def shared(d):
    """Items a packet reads from another store. Copy their passages in, or list their addresses."""
    j = json.loads((d / "evidence/custody-index.json").read_text())
    s = ""
    for x in (i for i in j["items"] if i.get("held") == "shared"):
        folder = (d / "evidence" / x["path"]).resolve()
        if not folder.exists(): folder = (d / x["path"]).resolve()
        assert folder.is_dir(), folder
        s += f"\n\n#### [shared item: {x['item_id']}]\n\n"
        if (folder / "transcript.md").exists():
            s += demote(clean("shared", (folder / "transcript.md").read_text())); continue
        title = json.loads((folder / "capture.json").read_text())["title"]
        s += f"{title}. **No passages are copied here.** The quotations are in the evidence table above. Check them at the source:\n"
        u = urls(folder)
        s += "".join(f"\n- {t}: <{a}>" if " " not in a else f"\n- {t}: {a}" for t, a in u) or "\n- A public court filing, on the docket named in the title."
    return s

# Case 13 is a correction about a private person's posts. The posts were deleted, and readers get the page only.
PAGE_ONLY = {"ctf1-corpus"}

def case(n, slug):
    d = R / "cases" / slug
    if slug in PAGE_ONLY:
        return (f"\n\n---\n\n# CASE {n}: {slug}\n\n**A correction, with no charge and no evidence section.** The person's posts are left out on purpose.\n\n"
                + demote(clean(f"{slug}/README.md", (d / "README.md").read_text())) + f"\n\n**END OF CASE {n}**")
    f = lambda p: f"\n\n#### [{p.relative_to(d)}]\n\n" + demote(clean(f"{slug}/{p.relative_to(d)}", p.read_text()))
    top = lambda k: sorted(d.glob(f"0{k}-*.md"))
    idx = (d / "evidence/custody-index.md").read_text()
    states = re.search(r"\*\*States:\*\*\s*([^\n]+)", idx)
    s = f"\n\n---\n\n# CASE {n}: {slug}\n\n**Custody states:** {states[1] if states else 'see the public index'}\n\n## Case {n}, Part 1: the case"
    for p in [d / "README.md"] + top(0) + top(1) + top(2) + top(6): s += f(p)
    s += f"\n\n## Case {n}, Evidence: passages relied on"
    T = sorted(d.glob("evidence/*/transcript.md"))
    old = [p for p in T if "**WITHDRAWN READING.**" in p.read_text()]
    for p in T:
        if p not in old: s += f(p)
    s += shared(d)
    if old:
        s += (f"\n\n## Case {n}, Evidence kept from a withdrawn charge (NOT relied on)\n\nThese items were written for a charge "
              "that the case has dropped. Their claims are not made any more. They are here so that you can check whether the charge was rightly dropped.")
        for p in old: s += f(p)
    s += f"\n\n## Case {n}, Part 2: the writer's answer to the defense"
    for p in top(3) + top(4) + top(7): s += f(p)
    return s + f"\n\n**END OF CASE {n}**"

prompt = (O / "PROMPT.md").read_text().rstrip()
cs = [case(i + 1, s) for i, s in enumerate(ORDER)]
listing = "\n\n## Case list\n\n| Case | Name |\n|---|---|\n" + "\n".join(f"| {i+1} | `{s}` |" for i, s in enumerate(ORDER))
(O / "all-28-cases-onefile.md").write_text(prompt + listing + "".join(cs) + "\n")
for r in range(7):
    a = r * 4
    note = (f"\n\n## This file holds round {r+1} only\n\nIt has Cases {a+1}–{a+4}. Do round {r+1} and stop. "
            "Where a case points to one that is not here, say so instead of guessing.")
    (O / f"round-{r+1}-cases-{a+1:02d}-{a+4:02d}.md").write_text(prompt + note + listing + "".join(cs[a:a+4]) + "\n")
# Round 8 compares the whole set. Every case's summary, charge and answer to the defense, with
# Cases 5-7 in full because no outside reader has seen their rewritten versions.
def short(n, slug):
    d = R / "cases" / slug
    if slug in PAGE_ONLY or n in (5, 6, 7): return cs[n - 1]
    f = lambda p: f"\n\n#### [{p.relative_to(d)}]\n\n" + demote(clean(f"{slug}/{p.relative_to(d)}", p.read_text()))
    s = f"\n\n---\n\n# CASE {n}: {slug} (shorter copy)"
    for p in [d / "README.md"] + sorted(d.glob("00-*.md")) + sorted(d.glob("03-*.md")): s += f(p)
    return s + f"\n\n**END OF CASE {n}**"
note8 = ("\n\n## This file is for round 8 only\n\nIt has all 28 cases. Do round 8 and stop. Cases 5, 6, 7 and 13 are complete. "
         "Every other case has its summary, its charge and its answer to the defense. Their evidence tables, source passages, timelines and "
         "demands are left out to keep the file readable. They are in the earlier round files, some of which have changed since. "
         "Do not mark something as missing evidence only because it is not in this file.")
(O / "round-8-all-cases.md").write_text(prompt + note8 + listing + "".join(short(i + 1, s) for i, s in enumerate(ORDER)) + "\n")
for p in sorted(O.glob("*.md")): print(p.name, p.stat().st_size, len(p.read_text().split()))
