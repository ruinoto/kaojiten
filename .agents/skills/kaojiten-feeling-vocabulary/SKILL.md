---
name: kaojiten-feeling-vocabulary
description: Use when adding shared feeling or depiction lookup concepts or assigning entries to them. Not when asserting attested usage.
---

Maintain `data/feelings.toml`: each concept has a stable id, paired en/ja label,
paired aliases and explicit family or entry assignments. Assign concepts where relevant; unassigned catalogue entries remain valid. Terms are editorial lookup aids; never
present them as attestations of usage, origin or a scholarly classification.

`feelings.expand` validates assignments and adds all aliases to normalized search
keys during the ordinary offline build. Preserve exact glyphs. A concept without
a relevant entry belongs in `gap`, with a paired reason; never pad its coverage.
When adding a family, update its assignments as part of the same contribution.

Run `python3 -m unittest discover -s tests -p test_feelings.py`, `python3 build.py`
and `node tests/browser.cjs`. The browser and Python checks derive aliases from
the vocabulary, and require every assigned face to be reachable through them.
The nearest-concept empty-result UI remains on the broader `feeling-vocabulary`
claim; this first slice changes the shared search index only.

For concrete depictions, maintain `data/depicts.toml`: each depiction has a stable
id, `standing = "editorial"`, paired en/ja terms, optional paired aliases and
explicit entry IDs. Describe visible animals, parts, actions, objects or symbols;
do not infer a species from generic ears or manufacture an absent specimen.
The generator adds these terms to both locales' search keys without changing
displayed or copied glyphs. Assignments aid retrieval, never attest usage.

Add representative English and Japanese depiction queries to
`tests/search-queries.json`, including expected and inappropriate excluded
entries. Run `python3 test_build.py`, `python3 build.py` and
`node tests/browser.cjs`. No entry is required to have a depiction, and neither
the vocabulary nor its checks impose a catalogue size limit.
