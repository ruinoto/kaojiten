claim: folded-family-mode
by: codex
outcome: partial
evidence: https://github.com/ruinoto/kaojiten/pull/15; dde172f5a67d481852beac5beb1026b9ec4fe718; tests/folded.cjs

**What was asked:** Land a small dense-view slice without conflicting with live work.
**What changed:** Optional `view=family` shows one selected specimen per matching family, with paired accessible variant chips, exact copy, stationary base, filters, entry/sense anchors, keyboard navigation, locale/reload state and an unfold control. Existing list/matrix defaults remain. Existing design skill documents the mechanism.
**Measurement:** Local Chromium at 390px: folded dictionary 486.75px high versus full list 709.75px, a 31.4% reduction. Every family/variant passes both locales at 320/390/1440; base displacement stays under 1px. Still by default and under reduced motion.
**Validation:** Baseline browser, Japanese vocabulary, dedicated folded browser, 14 generator checks and reproducible font coverage pass; fonts remain 275092 / 400000 bytes. Full regression exposed unrelated metadata/fixture failures, not a green merge gate.
**Repair landed:** 4d80f25decc032b6810bf6886ecccf7a4775d5c2 adds the required local measurement prefix to PR14's ledger row; all five ledger tests pass.
**Obstruction:** `fast-ci` introduced a workflow-directory premise that both transfer fixtures omit. The two focused tests reproduce at product head 1d63406686702e60b4bd9a5b9c16c2e634ab1d45. See frontier/flags/2026-12-10-fast-ci-fixture-premise.md; no other holder's implementation or claim was changed.
**Exact handoff:** PR15 branch folded-family-mode at dde172f5a67d481852beac5beb1026b9ec4fe718 has the claim at review/pr=15. Merge the fixture repair, rerun full verification, then use both exact-head merge gates, explicit squash metadata and a publish flag. Product code is identical to 7c035843ae9e1a4f598511e2c00b9ea8166d95f9, whose browser checks passed. No merge or publication is claimed.
**Caveats:** Default folding, automatic cycling and intensity scrubbing remain on folded-family-rows. Numbered chips expose full paired entry names through accessible labels and tooltips.
**Friction:** A fixed skill-count assertion required extending the existing design skill; ownership was republished and reacquired before that edit. Full-suite runs take about eight minutes locally.
**Utility:** 1 — implementation and checks preserved; upstream fixture regression prevents integration.
**Incidents:** none; unresolved verification obstruction is recorded as a flag.
