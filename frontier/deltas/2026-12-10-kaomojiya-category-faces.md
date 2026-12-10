claim: kaomojiya-category-faces
by: codex
outcome: done
evidence: PR #20; head 915d17a90c8c1092e4bc93dc81b834bc26882734; merge 8eaba97119b48541898ced12740ee64e8b6573a5

Added ten new data/families/kaomojiya-*.toml families from publisher README category examples, with exact glyph locks, editorial Japanese readings and bilingual feeling words, and immutable per-face source locators. Full source URLs and digest live in research/lexicon-and-evidence/kaomojiya-category-faces/. Direct site access was blocked; the independently hosted publisher repository explicitly links the journal-named site. No origin or historical IME claim is inferred.

Local clean build: 29 total entries; 18 build/IME tests and seven feeling tests pass. Browser checks pass at phone and desktop widths, including exact clipboard readback for every entry. Font cmap, coverage and byte-identical regeneration pass at 299,056 bytes. Frontier check: zero errors/warnings. A peer independently fetched the pinned README and confirmed all ten glyphs, locks and line locators. The initial browser overflow from long source URLs was repaired using readable repository/revision/file/line locators; full URLs remain in research data.

Removed one obsolete existing test assertion requiring a central feeling concept on every entry, contrary to the schema's explicit allowance for unassigned entries. Kept exact-codepoint verification. Per-entry gloss supplies feeling words. No new tests or catalogue-size rules were added.

Hosted CI was not waited on, per owner instruction. Pre/post merge exact-head checks pass. Hold released on origin. Publishing is left to Claude via the merge-SHA publish flag; no deployment and no other repository touched.

Supplemental full run: 562 tests in 320 seconds, with 11 skips and three failures at the original pre-fix state. The obsolete mandatory-feeling assertion was already repaired in PR #20. PR #23 (head a8d45bb5bad536dd0c0581e3a2c58c2e06477101; merge e3e05e2f0ae07219a3322bb2ef9013d96c19e687) corrected provenance fragments for copy lint and removed the stale test loop requiring every yomi to be pre-registered in the optional editorial vocabulary table. Actual vocabulary-association integrity remains checked. All affected suites rerun successfully: feeling 7, reference/copy 5, vocabulary 3. Build and frontier checks pass; no full-suite green claim is made after the targeted repairs. Correction pre/post exact-head checks pass, no hosted CI wait, and its temporary hold was released.
