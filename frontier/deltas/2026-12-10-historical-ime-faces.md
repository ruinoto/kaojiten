claim: historical-ime-faces
by: codex
outcome: done
evidence: research/lexicon-and-evidence/historical-ime-faces/README.md

# Historical IME faces: 43 exact candidates

**Claim:** historical-ime-faces
**Status:** done
**Utility:** 3

Added 43 new family files from tiwanari/emoticon source.txt at 3df8debd54eab6c6510fdd05e0ebc7773b4e3170, with exact glyph locks, attested @-prefixed readings, editorial feeling glosses and per-face line locators. Full source URLs and MIT notice live in research/lexicon-and-evidence/historical-ime-faces/. Vector was blocked and is not claimed as verified.

Eleven more exact candidate records remain in font-follow-up.json for a later font batch; no source spelling was altered. Next batch can supply missing Thai, Yi, Gurmukhi, Canadian-syllabic and segment-sign glyphs, or mine additional source categories.

FontTools retained a mirrored fullwidth closing-angle cmap alias. Font generation now accepts a saved cmap containing all requested codepoints and records actual retained glyphs. Required coverage, hashes and reproducibility remain checked. No tests or catalogue-size rules added.

Local verification: data/source-row agreement, generated 72-entry bilingual site, font cmap/hash/coverage/reproducibility (326,352 bytes), existing build/IME/feeling tests. Full existing suite and browser results are reported in the PR. No hosted CI wait; user instruction takes precedence over the inherited wait requirement.
