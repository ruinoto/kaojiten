---
name: kaojiten-verify-glyphs
description: Use when changing glyphs, fonts, specimen layout or copying. Not when editing prose alone.
---

1. Compare exact code points with each lock and reject direction controls.
2. After any site-facing text or glyph changes, regenerate offline WOFF2 subsets with `python3 .agents/skills/kaojiten-verify-glyphs/scripts/subset_fonts.py`. Install the pinned editing dependencies from `.agents/skills/kaojiten-verify-glyphs/scripts/requirements.txt` beforehand. Original TTFs and their licenses live in `vendor/fonts/`; only committed WOFF2s and licenses in `assets/fonts/` ship. The script reads all shared TOML strings and generated Unicode anatomy labels and generator/browser source characters, preserves layout tables and variable weights, then records each saved font's actual cmap and SHA-256 in `assets/fonts/manifest.json`. It does not fetch anything.
3. Run the same script with --check after building. It compares actual WOFF2 cmaps, regenerates into a temporary directory and checks byte-identical results. The stdlib build and tests verify manifest hashes, unicode ranges, every built page's text/labels plus dynamic UI corpus; font bytes are reported without a fixed catalogue-growth cap. Never bypass missing-character failures; regenerate. Check Arabic waw, Latin small capital U, combining marks, symbols and half-width kana.
4. Keep BIZ UDGothic first for specimens and verify its ASCII font runs and half-width advances. Font scopes in `data/fonts.toml` limit BIZ to specimens and fixed sentences, Mono to ASCII anatomy labels, and Arabic/Symbols to code points absent from preceding fonts. Report total font bytes; preserve coverage as the catalogue grows.
5. Keep specimens LTR-isolated with lang ja; never put controls in strings.
6. Run clipboard readback for every entry at phone and desktop sizes.
7. Verify the punctuation/waw/effect Range ordering fixture, plus performances and reduced motion.

Touches: `data/families/`, `assets/fonts/`, `assets/style.css`, `tests/browser.cjs`, `font_assets.py`, `data/fonts.toml`, `assets/fonts/manifest.json`, `vendor/fonts/`, `.agents/skills/kaojiten-verify-glyphs/scripts/subset_fonts.py`, `.agents/skills/kaojiten-verify-glyphs/scripts/requirements.txt`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
