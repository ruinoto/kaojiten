---
name: kaojiten-add-example
description: Use when adding senses, attributed claims or fixed-sentence comparisons. Not when generating variants, timelines or typed-language entries.
---

1. Capture the idea in `docs/ideas.md` before extending the mechanism. Keep the face as the entry, with optional sense tables containing stable id, paired gloss and note. Age, era and community are optional paired fields, never requirements.
2. Add claims independently with stable id, paired text and attribution, status verified or unverified, and evidence attached to each claim. Evidence contains paired source title/paraphrase, URL and ISO date. Verified claims require evidence; only verified claims may enter generated HTML or JSON. Preserve disagreements as distinct attributed claims. Do not infer demographic usage from a sample without supporting evidence.
3. Create shared example TOML with paired name, fixed sentence repeated exactly across locales, sentence_lang, paired translation, kind, explicit separator and row tables. Each row identifies an entry and sense, paired reading, exact combined text and its code point lock. Empty separator means no space. Attested examples require evidence; constructed examples cannot carry demographic/time metadata or serve as evidence for claims.
4. Render comparisons on the locale page. The fixed sentence is right-aligned, each face begins at the same x, and the reading links to the sense anchor. Senses link back to the example. Clearly label constructed examples in both languages. Copy only the entry glyph from data.
5. Test invalid references, spacing, constructed-evidence rejection, verified-only publication, reciprocal anchors, bilingual parity and exact clipboard. Regenerate font subsets after text changes, then run all checks.

Touches: `reference.py`, `data/examples/`, `data/families/`, `build.py`, `views.py`, `tests/test_reference.py`.
Verification: `python3 test_build.py` and `node tests/browser.cjs`.

## Personas and relayed rituals (owner direction, 10 December 2026)

Optional sense fields `persona`, `construction` (paired `position` and `words`),
`expected_reply`, and ordered `turn` records describe identities in context.
Every enriched sense carries `standing` (`primary-verified` or `relayed-unverified`)
and `provenance` with paired `source` and an exact source `locator` URL.
Publish relayed senses with their visible standing and journal provenance; do not
upgrade a relay into primary verification. This supersedes the verified-only
rule above for these explicitly labelled senses. Existing attributed claim
records retain their separate publication policy.

Turns preserve `speaker`, exact `text`, its `codepoints`, paired `translation`,
and an optional `entry` reference. A faceless reply needs no entry; repeated
speaker IDs preserve a returning speaker. Build search from both locales of the
sense fields and turn text. Keep original entry clipboard strings unchanged.
No added tests or catalogue-size limits for this owner-directed contribution.
