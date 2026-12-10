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
