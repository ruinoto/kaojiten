---
name: kaojiten-design
description: Use when changing dictionary layout, comparison, search, filters or keyboard interaction. Not when adding isolated promotional pages.
---

1. Capture new behavior in `docs/ideas.md`. Keep each locale on one page; stable family and entry anchors identify sections and rows. Generate old-route redirects in `_redirects` and do not create detail pages.
2. Use BIZ UDGothic first for specimens with tested vendored fallbacks. Specimens are 15–16px, metadata 11–12px, with at most three sizes (11, 12, 16px) and leading about 1.3. Never apply palt to specimens. Use hairline rules, tight gutters, one accent and no hero, cards, gradients or scroll effects.
3. Primary locale text and the paired secondary language appear together. Use a narrow secondary column on desktop and a second 11px line on phones. Face, name and copy remain visible; supporting information folds. Rows are at least 32px tall and expand in place on tap. Copy is separate and copies the exact face only.
4. Preserve prefix/base/suffix alignment in list and matrix. A matrix uses effect rows × intensity columns, with copyable cells from the same entries. On narrow phones, labelled effect/intensity cells stack to preserve legible glyphs without horizontal scrolling. Fixed-sentence examples reuse alignment with sentence, face and linked reading; their sentences never enter the clipboard.
5. Keep gesture, effect, intensity and provenance facets with live counts and search in the URL query. Inline tags apply filters. Keyboard: / focuses search, j/k selects rows, c copies, p plays, Enter expands. Ignore shortcuts while editing a form field.
6. Search indexes explicit entry `yomi`/`mimetic` arrays, paired lookup `gloss`, sense glosses and example readings. Lookup aliases are editorial retrieval aids, not usage attestations. Never index unverified claims. Fold width, case and kana only in search keys; preserve exact glyphs. Extend `tests/search-queries.json` for both Python and both browser locales.
7. At 1440×900 all dictionary entries and the facet bar fit without scrolling; at 390×844 at least 14 dictionary rows fit above the fold. Test all text at 11px or larger, specimen ASCII from BIZ UDGothic, exact copy, old-anchor routing, expansion, filters, shortcuts, matrix, bidi, live reduced motion and no overflow at 320/390/1440. Preserve the 400,000-byte subset budget unless a measured increase is reported.

Touches: `assets/style.css`, `assets/app.js`, `build.py`, `data/ui.toml`, `data/fonts.toml`, `tests/browser.cjs`.

Verification: `python3 test_build.py` and `node tests/browser.cjs`.
