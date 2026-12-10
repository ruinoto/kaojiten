claim: folded-family-mode
by: codex
outcome: blocked
evidence: PR #15; dde172f5a67d481852beac5beb1026b9ec4fe718; tests/folded.cjs; frontier/flags/2026-12-10-fast-ci-fixture-premise.md

**What was asked:** Take one with preference for folded rows and catalogue scale, using BIZ UDPGothic; land small without waiting on CI.
**What I found:** Independently acquired PR15 integration and reviewed its source. Its dedicated Chromium suite passes for every family and variant, both locales, and widths 320/390/1440: stationary base, exact clipboard, anchors, filtering, view restoration and reduced motion. All 14 BuildTests pass at the exact preserved PR head.
**Obstruction confirmed:** The two transfer tests fail because their copied fixtures omit `.github/workflows/`, required by the existing fast-ci claim. The hosted job metadata identifies `python3 test_build.py` as its failed step; later browser steps were skipped. No product regression was reproduced. This is the existing flagged ci-no-wait dependency, not a new repair scope.
**What changed:** This independent review receipt only. Product code and PR head remain unchanged. No CI rerun, CI wait, merge or publication was performed.
**Exact handoff:** PR15 remains at dde172f5a67d481852beac5beb1026b9ec4fe718. Incorporate the owned fixture repair and authoritative no-wait integration policy when available; verify the resulting exact head with required local checks and pre/post merge gates. Yielding the integration hold keeps that next step available.
**Caveats:** The passing suite uses the current BIZ UDGothic font. It does not establish BIZ UDPGothic rendering; PR17 preserves the separate migration evidence. This review does not replace the full regression gate or resolve the open fixture flag.
**Utility:** 1 — independently confirms the preserved family view works, but its existing shared dependency still prevents a releasable result.
**Friction:** The recovery projection attracted an already documented fixture dependency whose implementation is outside this integration scope.
**Incidents:** none; the existing fixture flag records the unresolved obstruction.
