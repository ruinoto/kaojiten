---
name: kaojiten-add-performance
description: Use when adding or attaching optional motion to specimens. Not when changing copied glyphs or creating automatic motion.
---

1. Define an id and paired name in the performance vocabulary.
2. Add steps targeting nonempty prefix, face, arm or suffix parts. Translate uses coordinate pairs; opacity uses values from zero to one. Durations are positive seconds.
3. The first step has no begin field; later steps use part+offsets referencing an earlier step. Use one step per part. Optional key_times must start at zero and end at one.
4. Attach the performance id to chosen entries. The generator emits unique entry-prefixed SMIL ids, indefinite initial begin and fill remove.
5. Keep exact HTML visible at rest, measure Range rects after fonts load, and use the aria-hidden SVG only while playing.
6. Run time-scrubbing, face alignment, reduced-motion and post-play clipboard checks.

Touches: `data/performances.toml`, `data/families/`, `catalog.py`, `build.py`, `assets/app.js`, `assets/style.css`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
