---
name: kaojiten-fold-families
description: Use when maintaining the optional compact family view. Not when adding automatic animation or changing exact specimens.
---

1. Derive variant chips from every family's entries; use the exact entry IDs and paired names for accessible controls. Keep specimens in the existing aligned prefix/base/suffix layout.
2. Show one matching entry per family in family view. Choosing a chip fixes that entry and stops any hidden performance. Never start motion automatically, including under reduced motion.
3. Preserve search, facets, Japanese vocabulary filtering, entry and sense anchors, exact copy and keyboard interaction. Persist view=family through reload and locale switches. Unfold restores the full matching list; matrix remains separate.
4. Keep the baseline list as default for this bounded slice. Default folding, cycling and intensity scrubbing belong to folded-family-rows and must meet its additional stop test.
5. Test every data-derived family/variant in both locales at 320/390/1440, base position, clipboard, URL state, filters, anchor selection, list restoration and reduced motion.

Touches: `views.py`, `assets/app.js`, `assets/style.css`, `data/ui.toml`, `tests/folded.cjs`.
Verification: `python3 test_build.py`, `node tests/browser.cjs`, `node tests/vocabulary.cjs`, `node tests/folded.cjs`.
