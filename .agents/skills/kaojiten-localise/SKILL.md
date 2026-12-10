---
name: kaojiten-localise
description: Use when editing any site-facing language. Not when editing English-only agent documentation or Unicode standard names.
---

1. Keep en and ja nonempty together in the same TOML field. The recursive copy lint rejects missing or extra locale keys and blank or non-string translations, including nested records. UI belongs in the UI vocabulary; tag labels belong in the tag vocabulary.
2. Use concise Japanese: gesture = しぐさ, effect = 効果, intensity = 強さ, copy = コピー, anatomy = 文字の構成.
3. Keep half-width kana and combining marks as written; normalization is only for search keys.
4. Preserve strict Japanese line breaking, auto-phrase when supported and palt on headings.
5. Run pairing and route-parity checks, then both-language search checks.

Touches: `data/ui.toml`, `data/tags.toml`, `data/families/`, `data/effects.toml`, `data/performances.toml`, `assets/style.css`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.

Reference copy policy:

- Names are dictionary labels; usage is one short factual clause describing a context.
- Write Japanese independently as terse nominal endings or である調. Write English from the meaning. No coaching, slogans, stacked adjectives or decorative introductions.
- Use only the page title; remove redundant intro lines. A constructed reading describes a possible interpretation, not a usage claim.
- The lint below is a conservative fragment heuristic, not a grammar parser: two or more sentences lacking a finite predicate are rejected. Review all prose in addition to running it.
- UI length limits and banned phrases are authoritative in this JSON block, read by the lint test. Add recurrent wording problems here.

```json
{"ui_limits":{"en":64,"ja":40},"banned":{"en":["one face.","a change of emphasis","just as it is","little win","its own frame","make some room","take a brief","enjoy a","your ","you ","please ","try clearing","small differences","crisp accent","gentle sparkle"],"ja":["お気に入り","そっと","楽しんで","自分のため","小さな成功","小さな達成","してみましょう","してください"]}}
```

Additional files: `copy_lint.py`, `tests/test_reference.py`.
Additional verification: `python3 -m unittest discover -s tests -p 'test_*.py'` (also run by the main test suite).
