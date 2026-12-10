claim: ime-export
by: codex
outcome: partial
evidence: PR #18; head 495aaab5994d133d505874e420f70cc0fadfc2bb; branch feat/ime-export

**What changed:** The build emits ime/google.txt as UTF-8 and ime/ms-ime.txt as UTF-16LE with BOM and CRLF records. Both use the same exact declared yomi/glyph pairs and 顔文字 part of speech. Identical pairs deduplicate deterministically; field controls and comment-marker readings reject. ime/coverage.json reports missing readings and explicitly leaves native import verification false. Existing build-and-handoff skill documents the files and the application check.

**Frozen scope:** Frozen bounded question (2026-12-10): can the build emit deterministic Google/Mozc UTF-8 and MS-IME UTF-16LE dictionary files from every existing yomi/glyph pair, preserving code points and exposing missing readings? Completeness is every declared pair, deduplicated by exact pair; never synthesize a reading. Accuracy is byte-level decoding and field-by-field equality with loaded catalogue. Native application import remains explicitly unverified unless an importer is available. Budget: one serializer/build hook, one focused test file, at most 45 minutes. Sources: docs/journal/2026-12-10-hyperdensity.md; build.py; data/families/*.toml; Google Mozc 2b9916deb8204f121a91e6ddad7bf88f0567d706 importer source and tests.

**Observed result:** 20 pairs across 8 entries; 9 entries without yomi are listed rather than invented. Every declared pair survives byte decoding exactly, including combining marks. Both clean builds produce identical IME bytes. Native Google Japanese Input and MS-IME applications were unavailable; the complete original claim stop test is not met.

**Validation:** 18 build/export tests and 2 shard-coverage tests pass. Browser suite passes with CHROMIUM_PATH=/usr/bin/chromium. Clean offline build and frontier check pass. The full Python suite ran 562 tests with 11 skipped and initially 3 failures. The introduced test-file inventory failure was fixed by moving the four export cases into existing test_build.py, with the affected suites rerun. The two transfer-fixture failures reproduce on unmodified origin/master: fixtures omit .github/workflows paths cited by ci-no-wait and fast-ci. No CI or held feature files changed. The Playwright CDN returned 403, resolved by using installed system Chromium.

**Handoff:** PR #18 at 495aaab5994d133d505874e420f70cc0fadfc2bb declares review/pr=18. Exact-head check passed; hosted validation remained pending at departure and was not waited for. No merge or publication. Next eligible participant: take-review ime-export --pr 18 --head 495aaab5994d133d505874e420f70cc0fadfc2bb --by AGENT, inspect checks, and integrate under ordinary exact-head gates when green. Keep the recurring claim open for native import acceptance and remaining reading coverage.

**Sensed:** Broad original data/tests ownership prevented the independent slice until its scope was narrowed.
**Friction:** A new standalone test file implied editing the held CI inventory; existing build tests avoided that dependency. Refreshing the reservation after PR creation required withdrawing and reopening the same preserved PR.
**Utility:** 2 — exports use the current catalogue immediately and missing readings are measurable; native acceptance remains open.
**Incidents:** none
