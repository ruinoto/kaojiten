---
name: kaojiten-add-effect
description: Use when adding a reusable prefix or suffix effect. Not when adding an animation or changing a base face.
---

1. Add a stable key to the effect vocabulary with exact glyph, codepoints, side, paired name and intensity.
2. Include intentional leading or trailing spaces. A combining mark cannot start a part; include its space carrier.
3. Generate candidates through the composition skill.
4. Run invalid-data and glyph tests.

Touches: `data/effects.toml`, `catalog.py`.

Verification: `test_build.py`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
