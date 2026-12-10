# Idea log

Progression: captured → mechanism → skill → shipped. A shipped item includes reusable data, generator, verification and instructions.

| Idea | Status | Mechanism | Skill | Test |
| --- | --- | --- | --- | --- |
| Exact bilingual dictionary | shipped | Shared TOML + build.py | [Localise](../.agents/skills/kaojiten-localise/SKILL.md) | [Data and output](../test_build.py) |
| Compare a gesture | shipped | Family base and aligned effects | [Design](../.agents/skills/kaojiten-design/SKILL.md) | [Browser](../tests/browser.cjs) |
| Compose effect variants | shipped | Effect vocabulary + composition declarations | [Compose](../.agents/skills/kaojiten-compose-variants/SKILL.md) | [Data and output](../test_build.py) |
| Optional pump and sparkle | shipped | Part-based SMIL recipes | [Performance](../.agents/skills/kaojiten-add-performance/SKILL.md) | [Browser](../tests/browser.cjs) |
| Search and reverse lookup | shipped | Shared bilingual search keys and code point n-grams | [Design](../.agents/skills/kaojiten-design/SKILL.md) | [Browser](../tests/browser.cjs) |
| Small offline font subsets | shipped | Character corpus + offline WOFF2 subset generator + coverage manifest | [Verify glyphs](../.agents/skills/kaojiten-verify-glyphs/SKILL.md) | [Data and output](../test_build.py) |
| Typed-text specimen typography | shipped | BIZ UDGothic font configuration + compact comparison tokens | [Design](../.agents/skills/kaojiten-design/SKILL.md) | [Browser](../tests/browser.cjs) |
| Reference-work copy | shipped | Paired dictionary wording + copy lint policy | [Localise](../.agents/skills/kaojiten-localise/SKILL.md) | [Copy lint](../tests/test_reference.py) |
| Fixed-sentence sense comparison | shipped | Entry senses, attributed claims and example rows | [Examples](../.agents/skills/kaojiten-add-example/SKILL.md) | [Reference model](../tests/test_reference.py) |
| Hyperdense single-page dictionary | shipped | Anchored expandable rows + effect/intensity matrix + counted facets | [Design](../.agents/skills/kaojiten-design/SKILL.md) | [Browser](../tests/browser.cjs) |
| Find by reading, mimetic word and gloss | mechanism | Explicit lookup vocabulary, sense glosses and example readings; kana-folded keys | [Design](../.agents/skills/kaojiten-design/SKILL.md) | [Query corpus](../tests/search-queries.json) |

## Japanese vocabulary index

A folded index below the dictionary teaches Japanese lookup words in both locales.
Each `data/vocabulary.toml` record contains a Japanese word, kana, ASCII romanisation,
paired gloss, editorial standing and exact entry IDs. Names group specimens without
normalising them. Editorial words are retrieval aids, not attestations of usage;
relayed personas and cultural claims are not imported.

Selecting a word clears other filters, lists its faces in place and stores `term`
in the URL. Re-selecting or Reset clears it; reload, locale switches and entry
anchors preserve their existing behaviour. Every catalogue entry and every Japanese
`yomi`/`mimetic` alias must remain reachable. Maintain this view with the
[design skill](../.agents/skills/kaojiten-design/SKILL.md) and
[localisation skill](../.agents/skills/kaojiten-localise/SKILL.md).

Checks: `python3 test_build.py`, `node tests/browser.cjs`, `node tests/vocabulary.cjs`.
The dedicated tests derive all word-to-face associations from the data and check
expanded layout at 320, 390 and 1440 pixels.
