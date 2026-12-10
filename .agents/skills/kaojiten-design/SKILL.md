---
name: kaojiten-design
description: Use when changing comparison, search, filters or visual presentation. Not when adding isolated promotional pages.
---

1. Use the paper, ink, muted, rule and accent tokens; support prefers-color-scheme.
2. Keep generous specimen space and a shared three-column prefix/base/suffix grid. Base stays quiet; effects use the accent.
3. Keep row copying a large target and anatomy and Play as separate controls. Announce copy status inline.
4. Keep filter state in query parameters; match both languages and rank pasted glyphs by code point n-grams.
5. No marketing hero, repeated rounded cards, gradients or scroll effects.
6. Verify 320, 390 and 1440px, aligned faces, both themes and keyboard access.

Touches: `assets/style.css`, `assets/app.js`, `build.py`, `data/ui.toml`.

Verification: `tests/browser.cjs`, `test_build.py`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
