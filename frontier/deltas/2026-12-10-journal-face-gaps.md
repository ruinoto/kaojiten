claim: lexicon-and-evidence--journal-face-gaps
by: codex
outcome: done
evidence: PR #5; 3ccc41ae316cf5dfeca48984e12e99c449a2d17f; 02a35797f6de025eee99836c04c003ac6cfe7c8b; docs/journal/2026-12-10-journal-face-gaps.md

**Changed:** Preserved a finite inventory of 91 located occurrences and 81
whole specimen strings from the two journal exchanges at d8db0b7. Exact matches
and containment are separate; glyph locks preserve combining marks, NBSP and
ASCII/full-width grave differences. The inventory is not 77 missing face entries.
**Evidence:** Full source pin and byte digests are in the record. A separate
reader confirmed every selection and comparison; receipt on master 1a674d1.
External usage claims remain unverified. The initial rule was on disk before
reading but committed afterward; this limitation remains in the frozen record.
**Validation:** Extractor reproduction and four glyph-boundary tests pass.
Initial CI and local full-suite failure reproduced the inherited transfer fixture
omission (543 tests; one failure); upstream 9ded860 supplied its correction.
Targeted fixture test and all exact-head CI then passed. Pre/post merge gates pass.
**Integration:** GitHub squash merge 02a3579; no site-facing changes or publish flag.
The continuation is done. Programme remains open for other bounded investigations.
**Incident:** API-generated merge identity differs from the literal Louis identity
rule; preserved in swarm/incidents as 2026-12-10T133714Z-aaf179.md. No history rewrite.
**Next:** Before any candidate entry, reread its primary source and acquire normal
production ownership; spelling observations alone do not establish usage or origin.
