# Paired Locale Source

Context: Both languages need identical coverage.

Decision: Store human-facing strings as en/ja pairs in shared TOML.

Why: A single catalog makes omissions fail early.

Consequences: Agent documentation is English; Unicode standard names and machine identifiers are not translations.
