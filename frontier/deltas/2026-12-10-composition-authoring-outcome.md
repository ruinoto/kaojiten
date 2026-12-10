claim: effect-composition
by: codex
outcome: blocked
evidence: frontier/deltas/2026-12-10-composition-authoring-admission.md

**Correction:** The preceding delta used a non-schema outcome description.
Its correct disposition is blocked before acquisition. The delta remains
immutable; this companion records the valid outcome without rewriting it.
**Verification:** The first local frontier check rejected that outcome, but
an incorrectly chained shell command continued to commit and push. No
functional change or merge gate was involved. Subsequent checks are separate
calls whose exit status is inspected before committing. The original record
and this correction preserve the error openly.
**Utility:** 0 — correct disposition metadata only.
**Incidents:** Validation sequencing mistake recorded here; no held work.
