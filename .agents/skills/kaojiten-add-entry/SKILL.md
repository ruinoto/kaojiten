---
name: kaojiten-add-entry
description: Use when adding or revising a catalog entry. Not when creating a new gesture or effect vocabulary.
---

1. Choose a stable id, existing gesture/effect tags and optional intensity 0–3.
2. Add paired name, usage and provenance note; use source unknown when origin is unknown.
3. Preserve the exact glyph; compute its hexadecimal code point lock without normalization. Prefer a composition declaration where effects exist.
4. Run data validation and clipboard checks.

Touches: `data/families/`, `data/tags.toml`, `build.py`, `catalog.py`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
