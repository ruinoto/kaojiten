# Historical IME catalogue batch

Question and finite selection rule were frozen in frontier/claims/historical-ime-faces.toml before this selection: one 60-minute batch, exact source fields and per-face line locators, no origin claims, no new tests or size constraints.

The journal names Vector as a historical IME lead. Vector and kaomoji.com returned proxy 403 on 2026-12-10; no Vector content was read or verified. The supplemental source is tiwanari/emoticon, a Japanese Google IME dictionary, not a mirror of Vector. Its README explains import and its generator preserves @-prefixed triggers. Its MIT notice is retained verbatim in LICENSE-source.md (copyright 2013 Tatsuya Iwanari).

Source pin: 3df8debd54eab6c6510fdd05e0ebc7773b4e3170 (commit dated 2020-05-07). The repository has history in 2014, but no claim is made that every selected face existed then. source.txt SHA-256: 2cd833f39fa0ed2019923bde3bf35d8779a14523b8f961357bec752cbe7efd27.

Selected 54 rows; 43 ship in this batch and 11 remain verbatim in font-follow-up.json. The latter require Thai, Yi, Gurmukhi, Canadian syllabics or segment-sign coverage absent from the current vendored fonts. No face is altered to fit a font; those exact candidates are retained for an additional-font batch. Selected rows were chosen by direct reading of source.txt: short face/reaction candidates and a few intact text-bearing constructions, covering smiles, embarrassment, sorrow, surprise, determination and interaction. This is a selection, not an exhaustive inventory or frequency sample. selection.json records each exact field, codepoint lock and immutable line URL. No Unicode or whitespace normalization occurred; trailing source spaces are retained. One face per family respects the existing base-substring schema without assigning an artificial shared stem.

The source trigger with @ is attested. The unprefixed yomi, English label and bilingual feeling gloss are editorial retrieval aids, not attested usage claims. Generic @かおもじ triggers generated upstream are not duplicated here. Origin and population frequency are unknown. Long constructions are not split into invented standalone attestations.

The per-entry source locator uses the unique 12-character commit prefix and source.txt line to keep the rendered citation compact. selection.json supplies its complete immutable GitHub URL and full revision above.

Font-generation repair: FontTools retained BIZ UDGothic mirrored cmap aliases U+003E and U+FF1E while requesting their source-attested opening counterparts. The former became requested after the preceding source batch; U+FF1E remained an extra retained glyph. Requiring requested codepoints to be a subset of the saved cmap admits this harmless closure. The manifest is still derived from the saved font and all required coverage, hashes and reproducibility checks remain. No glyph string is changed.
