---
name: kaojiten-add-family
description: Use when introducing a new gesture family. Not when adding another effect to an existing gesture.
---

1. Choose a stable family id and paired name, short label and note.
2. Define the exact base. Only performances that animate an arm need explicit face and arm; otherwise the base stays undivided. If supplied, face + arm must equal base exactly. An empty arm is allowed.
3. Split only at grapheme boundaries: marks stay with their preceding character, including a space. Do not use ZWJ clusters in this schema.
4. Add at least one entry through the entry skill and verify all layouts.

Touches: `data/families/`, `catalog.py`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
