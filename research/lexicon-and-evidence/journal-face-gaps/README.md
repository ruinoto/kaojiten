# Journal face gaps

## Frozen investigation, 2026-12-10

Question: which exact face strings in the two 2026-12-10 kaomoji exchanges
are absent from the dictionary, and which have evidence sufficient for an entry?

Source pin: `d8db0b70cff008b7b9bf779757aa372287f9c0c3`.
Read the complete `1216-chatgpt-kaomoji-as-vernacular.md` and
`1240-chatgpt-kaomoji-in-context.md` in `docs/journal/2026-12-10-exchange/`,
then the two corresponding journal summaries. Compare only exact entry glyphs
in `data/families/*.toml` at that pin, without Unicode normalization.

Completeness rule: enumerate explicit one-line face specimens from those two
exchanges; exclude prose parentheticals, phonetic readings and body-only `orz`.
Keep construction-bearing specimens intact, and record any narrower face only
as an explicitly identified substring. Repeated exact strings share one row,
with all source locations. This is coverage of this finite source range only.
Accuracy rule: retain code points verbatim; distinguish reported interpretations
from direct source evidence. Absence is an exact-string observation, never proof
of a missing sense or historical origin. No relayed claim becomes site evidence.

Budget: at most 45 minutes, one extraction pass, one comparison pass and one
verification pass; at most one candidate entry if production ownership becomes
available. Stop with an explicit obstruction when no source-backed candidate can
be safely admitted. Preserve all rejected candidates and evidence limits.

## Result: a spelling inventory, not a usage corpus

**Observed, reproducible at the pin:** 91 selected occurrences yield 81 distinct
specimen strings against 16 catalog entries. Four strings exactly match entries:
`(^_^;)`, `( ˘ω˘ )`, `^_^` and `(´・ω・｀)`. These counts include constructions,
so the other 77 strings are **not** a claim of 77 missing dictionary faces.
The selection is a single-reader transcription; completeness remains provisional.
`inventory.json` records every selected source slice and exact glyph lock;
`extract.py --check` recomputes the comparison from immutable Git objects.

The useful differences are structural, not a new emotion taxonomy:

- `(^_^)` is absent as an exact entry although its interior `^_^` is present.
  The historical face in vernacular line 13 therefore is not covered merely by
  the existing caret-smile spelling. The vernacular journal's checked-claims
  table points to Wakabayashi's account, but this investigation has not reread
  that external page. A historical date or origin is not re-certified here.
- The context note's `(´・ω・\x60)` (line 192, shown here with the ASCII grave
  escaped) ends in U+0060 before the closing parenthesis; catalog `downcast`
  ends in U+FF40. Do not silently repair one to the other. Whether they should
  be aliases is unknown; this record establishes only the spelling difference.
- Context line 377 contains U+00A0 NO-BREAK SPACE inside its specimen.
  Line 398 has U+035C COMBINING DOUBLE BREVE BELOW after a space; line 397
  uses U+1DC5 and U+1DC4 combining tone marks after U+FF65. Whitespace folding
  or normalization would lose source distinctions before any font work begins.
- Context line 239 has four face frames followed by half-width kana. Lines 266
  and 272 are whole rotation/crowd constructions. They remain whole strings
  here; splitting them into unrelated catalog entries would discard sequencing.
- The five fixed-sentence examples already contain existing entry strings,
  including `(^^)`, even though the full sentences are not catalog entries.
  Lexical absence, construction absence and a new interpretation need separate
  comparisons. `contained_entry_ids` is explicitly only a substring observation.

**Disposition:** no site entry admitted. All external cultural/usage claims in
these two exchanges remain relayed; the companion journal says the 43-source
attachments were never received. At acquisition, live `reference-copy` owned
`data/`, the generator, fonts and tests, so a production change was unavailable.
The next bounded step is to reread the primary Wakabayashi page for `(^_^)`, then
acquire a production claim after the conflicting hold releases. It can use the
existing entry schema with an exact glyph lock; no new schema follows from this
inventory. For other strings, read their named primary source before choosing a
sense, reading, persona or historical claim. No fabricated source URL is supplied.

**Limits and rejected shortcut:** regex-delimited parentheses would miss bare
`^^`, open `(:3____`, the combining-mark faces and the unbracketed fandom face,
and would split the action strings. Selection is explicit instead. The frozen
rule was written to disk before the source read, but was not committed before
that read; this procedural limitation is preserved, not retroactively repaired.
The artifact is therefore a provisional research lead, not a checked corpus.
