#!/usr/bin/env python3
"""Regenerate custody-index.{md,json} from evidence/*/capture.json.
Run from cases/ctf1-corpus/evidence/. The six post records were deleted on 2026-12-31."""
import json, glob, datetime, collections
GEN=datetime.date.today().isoformat()
rows=[json.load(open(cj)) for cj in sorted(glob.glob("*/capture.json"))]
states=collections.Counter(r.get("custody_state","?") for r in rows)
idx={"generated":GEN,"generator":"evidence/build-custody-index.py",
     "item_count":len(rows),"charge":"WITHDRAWN 2026-12-31",
     "custody_states":dict(states),
     "items":[{k:r.get(k) for k in ("item_id","custody_state","sha256_transcript")} for r in rows]}
json.dump(idx,open("custody-index.json","w"),indent=2)
L=["# CANONICAL CUSTODY INDEX — CTF-1 correction","",
   "*Mechanically derived from `evidence/*/capture.json` by `build-custody-index.py` — regenerate, do not hand-edit.*","",
   "> **This index governs** custody state. **The charge is withdrawn.** See `../README.md`.","",
   f"**Generated:** {GEN} · **Items:** {len(rows)} · **States:** "+", ".join(f"{k} {v}" for k,v in states.items()),"",
   "| Item | Custody | sha256(transcript) |","|---|---|---|"]
for r in rows:
    h=(r.get("sha256_transcript") or "")[:12]
    L.append(f"| `{r['item_id']}` | {r.get('custody_state','')} | `{h}…` |")
L+=["","Six post records were deleted on 31 December 2026 by Endorphin's decision. See `../05-custody-manifest.md`.","",
    "## Regenerate","","```bash","# from cases/ctf1-corpus/evidence/",
    "python3 build-custody-index.py","for d in */; do (cd \"$d\" && sha256sum -c sha256.txt); done","```",""]
open("custody-index.md","w").write("\n".join(L)+"\n")
print(f"regenerated: {len(rows)} items, states={dict(states)}")
