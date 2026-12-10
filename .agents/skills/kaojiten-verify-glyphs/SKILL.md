---
name: kaojiten-verify-glyphs
description: Use when changing glyphs, fonts, specimen layout or copying. Not when editing prose alone.
---

1. Compare exact code points with each lock and reject direction controls.
2. Check bundled font cmaps cover every specimen character including Arabic waw, Latin small capital U, combining marks, symbols and half-width kana.
3. Keep specimens LTR-isolated with lang ja; never put controls in strings.
4. Run clipboard readback for every entry at phone and desktop sizes.
5. Verify the punctuation/waw/effect Range ordering fixture, plus performances and reduced motion.

Touches: `data/families/`, `assets/fonts/`, `assets/style.css`, `tests/browser.cjs`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
