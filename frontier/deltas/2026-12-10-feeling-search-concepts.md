claim: feeling-search-concepts
by: codex
outcome: done
evidence: PR #14; head 1e313ae3f96cb7ea1162fe07ee5bad7a39de96c9; merge 1ad646757f8e3b772e0083658825e2bee35b7e88; data/feelings.toml; tests/test_feelings.py

**Shipped:** Four shared bilingual feeling concepts assign all 17 current
entries and expand their search keys. English and Japanese labels and aliases
reach every assigned face in both locales. Sad, happy, sorry and tired now work
without per-query entry edits. A separate embarrassment coverage gap has no
assigned face. These are editorial retrieval aids, not usage attestations or
an adopted scholarly classification.
**Verification:** All hosted checks passed at the exact PR head, including the
full Python suite, font reproducibility and both browser suites. Pre/post merge
checks passed with the expected head enforced. Local BuildTests (14), feeling
coverage (7), reference/copy (5) and CI inventory (2) tests passed, as did both
browser suites. Font coverage/reproducibility passed at 275,092/400,000 bytes.
The clean merge built with `python3 build.py --base /kaojiten/`.
**Scope:** This bounded search-index slice leaves nearest-concept empty-result
UI, broader kanji aliases and replacement of legacy per-entry lookup glosses on
feeling-vocabulary. The original density rule is unchanged. The proposed
catalogue-scale-verification rule remains blocked pending owner approval; its
claim records the exact decision and no implementation was begun.
**Friction:** Build fixtures now copy the new module and count its skill. The CI
inventory includes the data-derived feeling suite. Expanding ownership after
opening the PR required withdrawing the preserved PR, ordinary reacquisition
under the same checkout identity, and reopening the same PR; all gates ran at
the final head. No independent-review identity was manufactured.
**Sensed:** Narrow search data and generator changes could land alongside the
Japanese word view without touching its held renderer or the held font assets.
**Utility:** 2 — merged shared lookup vocabulary replaces another recorded gap.
**Incidents:** None; configured acquisition refusals were ordinary stops.
