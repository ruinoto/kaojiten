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
