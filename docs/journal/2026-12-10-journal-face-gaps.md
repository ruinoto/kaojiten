# Exact spellings before new entries (10 December 2026)

**Prior belief:** searching for a familiar face would tell us whether the journal
material was already represented. **Changed evidence:** exact catalog equality
and substring containment answer different questions. The two verbatim kaomoji
exchanges contain a historical `(^_^)`, while the pinned catalog contains its
interior `^_^`; the ASCII-grave downcast spelling is also distinct from the
catalog's full-width-grave spelling. Neither difference proves a new sense.

The [finite inventory](https://github.com/ruinoto/kaojiten/blob/0139bbbaa6a8f309c0e14ebc9eba870627cebc13/research/lexicon-and-evidence/journal-face-gaps/README.md)
pins both exchanges and all seven family files at
`d8db0b70cff008b7b9bf779757aa372287f9c0c3`. It records 91 occurrences,
81 distinct whole strings and four exact entry matches against 16 entries.
The remaining strings include entire utterances and multi-frame constructions:
this is not a claim of 77 missing faces. Every selected occurrence has its source
line, character slice and unnormalized code-point lock. The generator reads Git
objects offline and checks recorded byte digests and matches.

**Mechanism:** keep exact face spelling, whole construction, substring presence
and usage evidence separate. The record preserves a non-breaking space,
combining marks following spaces or half-width punctuation, and action frames
that a parentheses-only extractor would split or miss. **Cheap falsification:**
reproduce the pinned slices and matches, then reread both complete exchanges for
omissions. Four focused tests cover the important spelling boundaries.

## Independent reading receipt

A separate reader in `research/journal-reply-rituals` read both complete pinned
exchanges alongside the selections at PR #5 head
`0139bbbaa6a8f309c0e14ebc9eba870627cebc13`, including a separate reread of
context lines 80–175 after truncated output. The reader found no omitted explicit
one-line specimen under the recorded exclusions and no mistranscription, and
independently recomputed all 91 slices, code-point locks and exact/contained IDs
for the 81 strings against 16 entries. This supports the finite transcription
and comparison observations only. It does not certify primary usage or cultural
claims. The original record's pre-read rule was written before reading but
committed afterward; that procedural limitation remains visible.

**Outcome:** the spelling inventory and comparison have independent support;
external attestation remains unverified. No site entry is promoted. The existing
`reference-copy` hold blocked production paths during this work. A next small
entry candidate is `(^_^)`, after rereading Wakabayashi's primary account and
acquiring production ownership. Other candidates need their named original
sources; the missing 43-source attachments cannot supply evidence.
