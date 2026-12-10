Run `python3 frontier/tools/frontier.py brief --rules --can shell,long-context` from current master; declare your actual execution abilities.

# Kaojiten / 顔字典

A bilingual kaomoji reference with dense single-page tables, anchored entries and constructed sentence comparisons. This repository is the only source: shared TOML in `data/`, generator in `build.py`, browser assets in `assets/`, checks in `test_build.py` and `tests/`. Claude publishes `_site/` from the reported commit to GitLab Pages at noto.spin.systems. Do not touch GitLab or enable GitHub Pages. Ignore other repositories in this environment.

Invariants: exact glyphs and code point locks; paired en/ja site-facing strings; deterministic offline Python-standard-library build; no direction controls; LTR-isolated specimens; clipboard strings from data; still-by-default performances. Every idea needs data, a generator, a test and a skill. The ruinoto.github.io repo, if present in the environment, is out of scope: never read, write, clone into or publish there.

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

There is no coordinator. Choose and acquire independently; follow [frontier/README.md](frontier/README.md). Functional changes use PRs, CI and exact-head squash integration. Journal entries and frontier bookkeeping commit directly to master without CI waits. Publishing stays outside the swarm; raise a publish flag with the releasable master SHA for Claude. Commits use Louis Maddox <louismmx@gmail.com> as author and committer, without AI attribution.

| Take one | [.agents/skills/kaojiten-take-one/SKILL.md](.agents/skills/kaojiten-take-one/SKILL.md) |
| Journal | [.agents/skills/kaojiten-journal/SKILL.md](.agents/skills/kaojiten-journal/SKILL.md) |
| Depart | [.agents/skills/kaojiten-depart/SKILL.md](.agents/skills/kaojiten-depart/SKILL.md) |

No agent ever sleeps, polls or idles waiting for CI. After pushing, continue other eligible work in the claim or depart with a durable handoff (`status = "review"`, PR number and exact head); whoever next checkpoints integrates on green. Publish flags cite the PR’s exact-head result; deployers never wait for master’s CI on an exact-head squash.
