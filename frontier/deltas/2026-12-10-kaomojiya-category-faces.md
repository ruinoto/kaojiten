claim: kaomojiya-category-faces
by: codex
outcome: done
evidence: PR #20; head 915d17a90c8c1092e4bc93dc81b834bc26882734; merge 8eaba97119b48541898ced12740ee64e8b6573a5

Added ten new data/families/kaomojiya-*.toml families from publisher README category examples, with exact glyph locks, editorial Japanese readings and bilingual feeling words, and immutable per-face source locators. Full source URLs and digest live in research/lexicon-and-evidence/kaomojiya-category-faces/. Direct site access was blocked; the independently hosted publisher repository explicitly links the journal-named site. No origin or historical IME claim is inferred.

Local clean build: 29 total entries; 18 build/IME tests and seven feeling tests pass. Browser checks pass at phone and desktop widths, including exact clipboard readback for every entry. Font cmap, coverage and byte-identical regeneration pass at 299,056 bytes. Frontier check: zero errors/warnings. A peer independently fetched the pinned README and confirmed all ten glyphs, locks and line locators. The initial browser overflow from long source URLs was repaired using readable repository/revision/file/line locators; full URLs remain in research data.

Removed one obsolete existing test assertion requiring a central feeling concept on every entry, contrary to the schema's explicit allowance for unassigned entries. Kept exact-codepoint verification. Per-entry gloss supplies feeling words. No new tests or catalogue-size rules were added.

Hosted CI was not waited on, per owner instruction. Pre/post merge exact-head checks pass. Hold released on origin. Publishing is left to Claude via the merge-SHA publish flag; no deployment and no other repository touched.
