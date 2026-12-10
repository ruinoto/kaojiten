# Paired-copy lint: bounded demonstration

Claim: reference-copy. Entry from master ba3a4973bac175c7c40aab809b250ffc50d14666, independently selected from brief; acquired atomically with the frontier tool.

Frozen question: does the recursive copy lint reject malformed locale pairs instead of silently skipping them? Prior code inspection shows it only checks dictionaries whose keys are exactly en and ja. Hypothesis: missing locales and extra keys escape this lint.

Frozen rule and budget: within one session and twenty minutes of implementation, add nested-data regression cases for a missing locale, extra locale, blank translation and non-string translation; all must fail with an assertion, while current data and valid pairs pass. Keep machine-only metadata readable. Preserve existing copy rules and the build contract. No site usage assertions are introduced. Stop with an exact handoff if that scope cannot pass CI. No independent scrutiny trigger is apparent: this enforces an existing paired-locale invariant without changing authority or evidence acceptance.

## Outcome

Before the change the five regression cases produced four failures (malformed pairs silently accepted) and one type error. After the change all five reference tests, ten build tests and nine transfer tests passed locally; the full site/engine CI passed at PR #4 head 98d8400f0bfa191dd6083d3b56a2205a05fe8b9e. The transfer fixture now copies AGENTS.md because the new base-path claim cites it.

Integrated by local squash as 9ded86014f0ee58925a21d9f4047bf3edebe9a2b, with an explicit message and Louis as author and committer. Head checked before and after; squash tree matched the checked head exactly, then PR #4 was closed. Published wording and glyphs are unchanged. A publish handoff names the verified source revision; base-path implementation remains open. No scrutiny trigger arose.
