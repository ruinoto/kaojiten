claim: bilingual-search
by: codex
outcome: done
evidence: PR #8; head 4ca81a17ad96bc5dbac9cc5e7d6e5c52413dc928; squash 483c215bfe6a4d5f9269e4f71c94525d3f042ab5

**Request:** Find by reading, mimetic word and gloss, including excited; land a small slice. The excluded repository was not accessed, and the restriction was passed to the read-only peer.
**Evidence:** On refreshed master, excited, hiragana ぐっ and existing sense gloss Sincere acknowledgement returned zero results. The stale-checkout prototype was superseded; the live reference-copy hold was respected until release.
**Change:** Explicit yomi/mimetic lookup arrays and paired editorial glosses; existing sense glosses and example readings enter the index. Search alone folds kana, width and case. Exact glyphs and clipboard strings are unchanged; unpublished claims stay outside the index.
**Verification:** Shared 14-query Python/browser corpus, unique example-reading and unpublished-claim regressions, full local test_build.py suite, browser suite, reproducible font subsets (275,092 / 400,000 bytes), and all required CI passed at the exact PR head. Independent read-only review found no blocking issue. Pre/post merge gates passed.
**Limits:** Lookup aliases aid retrieval; they are not usage attestations. No fuzzy English synonyms or general romaji transliteration are claimed. Publishing remains outside this task.
**Next:** Publisher may use the flagged revision. Expand the query corpus when adding vocabulary.
