claim: reference-copy
by: codex
outcome: done
evidence: PR #4; head 98d8400f0bfa191dd6083d3b56a2205a05fe8b9e; squash 9ded86014f0ee58925a21d9f4047bf3edebe9a2b; docs/journal/2026-12-10-paired-copy-lint.md

**What was asked:** take one, independently selected from the seeded surface.
**What I found:** The recursive copy lint skipped incomplete and extended locale maps, accepted blank text and raised a type error for non-string text.
**What changed:** Five regression cases now reject malformed nested pairs; valid pairs and machine metadata pass. Localisation instructions document the rule. Transfer fixture includes the instruction file cited by the new claim.
**Integration:** All CI green at the exact head; verified before and after local squash; matching tree; PR closed. Author and committer Louis Maddox.
**What's next:** BIZ UDPGothic/AA, base-path and thousands-of-entries search remain open; excited is recorded as an owner-reported failing query.
**Caveats:** Coverage remains unknown; no visible wording or glyph changes; no deployment.
**Incidents:** none
