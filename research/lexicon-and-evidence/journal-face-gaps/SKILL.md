---
name: reproduce-journal-face-gaps
description: Reproduce this finite journal inventory without treating relay text as usage evidence.
---

Run `python3 research/lexicon-and-evidence/journal-face-gaps/extract.py --check`
and `python3 research/lexicon-and-evidence/journal-face-gaps/test_inventory.py`.
The generator reads the pinned Git objects, not the latest working-tree sources.
`selections.json` gives one-based source lines and zero-based Python character
slices. Check every slice against the full source line before accepting a record.
The byte digests and unnormalized hexadecimal locks are in `inventory.json`.

Exact equality answers whether a specimen is an entry at the pin. Substring
containment answers only whether an existing glyph occurs inside it; it does
not establish a lemma, a meaning, an alias or a construction boundary.

To extend the work, preserve this pin and verdict and add a separately named
attempt with its own frozen rule. Read the actual external source before adding
any usage claim. Ordinary production ownership is required for catalog changes;
apply kaojiten-add-entry and kaojiten-verify-glyphs, including font regeneration.
