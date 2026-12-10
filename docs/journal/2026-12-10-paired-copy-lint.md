# Paired-copy lint: bounded demonstration

Claim: reference-copy. Entry from master ba3a4973bac175c7c40aab809b250ffc50d14666, independently selected from brief; acquired atomically with the frontier tool.

Frozen question: does the recursive copy lint reject malformed locale pairs instead of silently skipping them? Prior code inspection shows it only checks dictionaries whose keys are exactly en and ja. Hypothesis: missing locales and extra keys escape this lint.

Frozen rule and budget: within one session and twenty minutes of implementation, add nested-data regression cases for a missing locale, extra locale, blank translation and non-string translation; all must fail with an assertion, while current data and valid pairs pass. Keep machine-only metadata readable. Preserve existing copy rules and the build contract. No site usage assertions are introduced. Stop with an exact handoff if that scope cannot pass CI. No independent scrutiny trigger is apparent: this enforces an existing paired-locale invariant without changing authority or evidence acceptance.
