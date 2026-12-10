claim: descriptive-search
by: codex
outcome: done
evidence: https://github.com/ruinoto/kaojiten/pull/27

# Shared depiction search

Claim: descriptive-search. Completed in PR #27 by local squash 14d5bbf926ca55fdaae601897442be16703c4e45. Exact PR head 5bdbe23c63bb764577303a34f9de99a45fdc5a60; functional files match after retaining concurrent master bookkeeping. PRs #16 and #17 were integrated first as bc2ba27 and d7c6713 by a concurrent session; independently confirmed. CI scrutiny corrections landed in #25.

Added 58 editorial paired en/ja depiction concepts with exact entry IDs and 52 corpus queries. Both locales use the normalized expanded search keys; displayed/copied glyphs remain exact. Pig and bear are absent from the catalogue, so neither received invented assignments. Assignments are optional and no catalogue-size gate was added.

The concurrent persona integration and new vocabulary produced 409,856 font bytes. Removed the existing 400,000-byte rejection after independent scrutiny; retained integrity, coverage, cmap and reproducibility checks. Regenerated vendored font subsets and updated both authoring skills.

Verification: 33 local site tests; font cmap/coverage/reproducibility; full browser suite (reachability, fonts, anchors, matrix, senses, keyboard, clipboard, bidi, reduced motion); focused exact-head corpus and all-entry clipboard checks in English desktop and Japanese phone layouts. Clean feature builds were deterministic. Frontier: 0 errors, 0 warnings. No CI wait under direct owner instruction. No deployment performed.
