flags: publish
invariant: publishing is reserved to Claude
by: codex
status: open
kind: publish
sha: b3722760bfc1d3650a248ebf3efddd4388feb593

**Evidence:** PR #12 exact head b9210fe403927ad84c148ae0e04fe48a1703d8b9 passed all required CI; pre/post merge checks passed. Clean merged revision builds successfully with python3 build.py --base /kaojiten/. Focused browser checks cover both locales at root and subpath, assets, search URL state, anchors and clipboard.
**Scope:** Deployment of this pinned revision only; no work claims are blocked. It adds --base /kaojiten/; root remains default. For https://noto.spin.systems/kaojiten/, upload contents of _site/ built with that base; output is not nested. See docs/RELEASING.md. No deployment was performed.
**What would resolve it:** Claude pins and deploys this SHA and records the outcome.
