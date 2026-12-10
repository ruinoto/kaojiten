---
name: kaojiten-capture-idea
description: Use when a new idea, view, variant mechanism or motion is requested. Not when editing an instance already supported by a documented mechanism.
---

1. Add a captured item to `docs/ideas.md` with intended behavior and data model.
2. Implement or extend a reusable data schema and generator; move status to mechanism.
3. Add a test proving the behavior, including invalid input rejection.
4. Add or extend a skill with precise scope, steps, touched files and verification; move status to skill.
5. Record context, decision, why and consequences in `docs/decisions/`.
6. Run checks, then mark shipped with links to the skill and test. Do not instantiate a one-off before its mechanism exists.

Touches: `docs/ideas.md`, `docs/decisions/`, `.agents/skills/`, `data/`, `build.py`, `tests/`, `test_build.py`.

Verification: `python3 test_build.py` validates skill metadata and referenced paths; feature-specific browser checks run with `node tests/browser.cjs`.
