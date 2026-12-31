#!/usr/bin/env python3
"""Regenerate custody-index.{md,json} for this packet. Run from this directory.
Reads this packet's own items (*/capture.json) and any shared ledger stores it relies on.
Shared items are read in place, never copied: their own capture.json governs."""
import datetime, glob, json, os

SHARED = ["docs/evidence/sharma-declaration-ri-26-cv-00944-doc-4-14", "docs/evidence/anthropic-rsp-primaries-2026-12-17", "cases/anthropic-asl3-narrowing/evidence/anthropic-response-2026-12", "cases/anthropic-rsp-pause-removal/evidence/rsp-v3-announcement",
          "cases/openai-safety-commitments/evidence/preparedness-framework"]
ROOT = "../../../"
rows = [(ROOT + s, "shared") for s in SHARED] + [(os.path.dirname(p), "this packet") for p in sorted(glob.glob("*/capture.json"))]
items = []
for path, held in rows:
    c = json.load(open(path + "/capture.json"))
    items.append({"item_id": c["item_id"], "path": path, "held": held, "grade": c["grade"], "custody_state": c["custody_state"]})
states = {}
for i in items:
    states[i["custody_state"]] = states.get(i["custody_state"], 0) + 1
gen = datetime.date.today().isoformat()
json.dump({"generated": gen, "item_count": len(items), "custody_states": states, "items": items}, open("custody-index.json", "w"), indent=2)
out = ["# CANONICAL CUSTODY INDEX", "",
       "*Derived from each item's `capture.json` by `build-custody-index.py`. Do not hand-edit; regenerate.*",
       "*This index governs over any custody mark elsewhere in the packet.*", "",
       f"**Generated:** {gen} · **Items:** {len(items)} · **States:** " + ", ".join(f"{k} {v}" for k, v in sorted(states.items())), "",
       "| Item | Held | Grade | Custody |", "|---|---|---|---|"]
out += [f"| [`{i['item_id']}`]({i['path']}/) | {i['held']} | {i['grade']} | {i['custody_state']} |" for i in items]
out += ["", "`VERIFIED` is a custody state. It says the bytes are preserved, hashed and held by a second custodian. It does not say the content is true.", ""]
open("custody-index.md", "w").write("\n".join(out))
print(states)
