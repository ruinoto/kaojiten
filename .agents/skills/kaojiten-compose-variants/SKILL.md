---
name: kaojiten-compose-variants
description: Use when generating or choosing combinations of existing effects. Not when inventing one-off glyph strings without a reusable effect.
---

1. Run the candidate script with a family and optional --effects list. It enumerates base × effect combinations × all four intensities as JSON lines for human review.
2. A human chooses the effect ids; rerun with --choose and explicit --id, --name EN JA, --usage EN JA, --note EN JA, --gesture, --effect and --intensity.
3. The script writes a compose declaration, exact glyph and code point lock atomically; the build derives and compares the result.
4. Run validation and clipboard checks.

Touches: `data/effects.toml`, `data/families/`, `catalog.py`, `.agents/skills/kaojiten-compose-variants/scripts/compose.py`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
