# Kaojiten / 顔字典

A bilingual kaomoji reference with dense single-page tables, anchored entries and constructed sentence comparisons. This repository is the only source: shared TOML in `data/`, generator in `build.py`, browser assets in `assets/`, checks in `test_build.py` and `tests/`. Claude publishes `_site/` from the reported commit to GitLab Pages at noto.spin.systems. Do not touch GitLab or enable GitHub Pages. Ignore other repositories in this environment.

Invariants: exact glyphs and code point locks; paired en/ja site-facing strings; deterministic offline Python-standard-library build; no direction controls; LTR-isolated specimens; clipboard strings from data; still-by-default performances. Every idea needs data, a generator, a test and a skill.

| Task | Skill |
| --- | --- |
| Capture an idea | [kaojiten-capture-idea](.agents/skills/kaojiten-capture-idea/SKILL.md) |
| Add an entry | [kaojiten-add-entry](.agents/skills/kaojiten-add-entry/SKILL.md) |
| Add a family | [kaojiten-add-family](.agents/skills/kaojiten-add-family/SKILL.md) |
| Add an effect | [kaojiten-add-effect](.agents/skills/kaojiten-add-effect/SKILL.md) |
| Compose variants | [kaojiten-compose-variants](.agents/skills/kaojiten-compose-variants/SKILL.md) |
| Add a performance | [kaojiten-add-performance](.agents/skills/kaojiten-add-performance/SKILL.md) |
| Add senses or examples | [kaojiten-add-example](.agents/skills/kaojiten-add-example/SKILL.md) |
| Localise | [kaojiten-localise](.agents/skills/kaojiten-localise/SKILL.md) |
| Verify glyphs | [kaojiten-verify-glyphs](.agents/skills/kaojiten-verify-glyphs/SKILL.md) |
| Design a view | [kaojiten-design](.agents/skills/kaojiten-design/SKILL.md) |
| Build and hand off | [kaojiten-build-and-handoff](.agents/skills/kaojiten-build-and-handoff/SKILL.md) |
