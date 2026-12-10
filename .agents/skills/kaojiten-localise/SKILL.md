---
name: kaojiten-localise
description: Use when editing any site-facing language. Not when editing English-only agent documentation or Unicode standard names.
---

1. Keep en and ja nonempty together in the same TOML field. UI belongs in the UI vocabulary; tag labels belong in the tag vocabulary.
2. Use concise Japanese: gesture = しぐさ, effect = 効果, intensity = 強さ, copy = コピー, anatomy = 文字の構成.
3. Keep half-width kana and combining marks as written; normalization is only for search keys.
4. Preserve strict Japanese line breaking, auto-phrase when supported and palt on headings.
5. Run pairing and route-parity checks, then both-language search checks.

Touches: `data/ui.toml`, `data/tags.toml`, `data/families/`, `data/effects.toml`, `data/performances.toml`, `assets/style.css`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
