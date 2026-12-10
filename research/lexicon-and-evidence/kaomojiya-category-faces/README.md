# Kaomojiya category specimens

Source: publisher repository `kaomojiya-collection/kaomoji-collection`, commit `2ca1b394345a437bbec9e9b9445d1dd75ae3f7d4`, README.md lines 55–64. README lines 5 and 66 identify kaomojiya.org, the Japanese site named in the context journal. The publisher profile repository at commit `98f7013ee73e7f39d43c9c6092efcdade31587e1` also links this package and site.

Retrieved 2026-12-10 via GitHub API. README SHA-256: `5590f5c6c26c4a11f53e9298966104e69311c74867a7e5d7ab3861ee4d74ccb0`. Direct access to the site was blocked by the environment; these attestations are to the independently hosted publisher distribution, not a claim of having read the live website. No access restrictions were bypassed.

Selection: the ten short examples in the README category table, one per row. This bounded batch is not a bulk import of the collection. `specimens.json` locates each exact face. Characters and spaces are preserved without normalization; codepoint locks are generated from the selected strings. The source table supplies English category labels, not Japanese IME readings. All yomi and bilingual feeling words are editorial search aids, explicitly identified as such in each entry. No date of origin, population usage, or historical IME attestation is claimed. Animal labels do not themselves establish a feeling; affection/playfulness are editorial retrieval choices only.

The selection rule and source identity were inspected before this note was committed; this is a source-backed data batch, not a prospectively frozen corpus completeness study. Existing data loading/build and browser checks apply; no new tests or size rules were added.

Validation found a stale existing test assertion requiring every entry to have a central feeling concept, contrary to feelings.py allowing unassigned entries. Removed that assertion only; preserved the exact codepoint check. Per-entry gloss supplies bilingual feeling words without forcing a new global concept. No new test or catalogue-size rule was added.
