claim: japanese-vocabulary-view
by: codex
outcome: done
evidence: https://github.com/ruinoto/kaojiten/pull/13; data/vocabulary.toml; tests/test_vocabulary.py; tests/vocabulary.cjs

**Shipped:** Eight Japanese lookup words reach all 17 catalogue entries in both
locales. Each shows kana, ASCII romanisation and paired glosses. Selecting a word
filters faces in place, clears other filters and persists through reloads and
locale switching. Reset and entry anchors restore visibility. The index starts
folded below the dictionary, preserving density.
**Standing:** All mappings are editorial retrieval aids, explicitly labelled.
No relayed persona, historical or usage claims are promoted. Existing glyphs and
font subsets are unchanged.
**Verification:** Exact PR head bb08607d8a1bbf079e60e95aec63b507ad91cadd passed all
CI, including the full Python suite, subset comparison and both browser suites.
Both merge gates passed; merge is 4bcd0dad5305518385a2e799f80be17796112a29.
The combined master with base-path support builds cleanly and passes vocabulary
and root/subpath browser checks. Every data-derived term/face association is
checked in both locales at 320/390/1440 pixels, including URL state and reset.
**Friction:** The first full run exposed the explicit CI suite registry; the
workflow now runs vocabulary checks. Scope was declared and reacquired before
editing workflows. A cancelled pre-start attribution job passed on rerun.
**Sensed:** A small navigable vocabulary can ship without importing unverified
usage evidence or waiting for shared font work.
**Utility:** 2 — a merged vocabulary view replaces another representation gap.
**Incidents:** No unresolved operational incident. Hold released.
