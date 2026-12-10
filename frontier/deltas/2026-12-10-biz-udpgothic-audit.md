claim: typography-and-glyphs--biz-udpgothic-audit
by: codex
outcome: partial
evidence: source 4d80f25decc032b6810bf6886ecccf7a4775d5c2; research/typography-and-glyphs/biz-udpgothic-audit/metrics.json

**What was asked:** Take one, preferring folded families/catalogue scale with BIZ UDPGothic, without waiting on CI.
**What I found:** Shipped BIZ is UDGothic; pinned UDPGothic covers its 27 code points but has different advances. The browser name and half-width assertions explicitly require the old font.
**What changed:** Frozen, reproducible font-table audit with exact source/font/license pins and a migration handoff under specimen-aa-alignment; no production paths changed.
**What's next:** Independently reproduce the report, then integrate the research PR at its exact head. The existing specimen-aa-alignment claim owns font migration and reference-AA verification after conflicting production holds release.
**Caveats:** Provisional until second reading. Browser shaping, reference-AA alignment, new catalogue coverage and density gains remain unknown; no site result claimed.
**Sensed:** Production paths unavailable; used a disjoint programme investigation. The initial system Python lacked Brotli; pinned editing dependencies in an isolated environment resolved it.
**Incidents:** none
**Utility:** 2 | identifies exact incompatible font assertions and pins an accessible candidate for the existing migration.

Integration follow-up: independent reproduction matched metrics.json byte-for-byte with pinned dependencies. Owner-directed integration proceeds without waiting on CI; no production font change is included.
