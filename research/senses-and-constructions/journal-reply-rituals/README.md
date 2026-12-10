# Expected-reply constructions in the context exchange

## Frozen protocol — 10 December 2026

Question: which expected-reply constructions in the saved context exchange are absent from the catalog, and what evidence prevents promotion?

Source pin: `d8db0b70cff008b7b9bf779757aa372287f9c0c3`.
Read range: the complete `docs/journal/2026-12-10-kaomoji-in-context.md` and lines 1–120 of `docs/journal/2026-12-10-exchange/1240-chatgpt-kaomoji-in-context.md`; inspect all TOML under `data/` for the literal faces, phrases and fields relevant to the constructions found in that range. Read referenced catalog code only to interpret those fields. The absent `library/README.md` referred to by the frontier procedure supplies no evidence.

Completeness: enumerate every explicitly described multi-turn exchange in this finite range, including each supplied face, turn order, phrase and source locator. Do not extrapolate beyond the range or count this as global coverage.

Accuracy: distinguish exchange assertions (relayed, unverified) from our literal catalog observations and from constructed proposals. Preserve exact glyphs and give code points for face strings. A catalog match proves only that a string or field exists. A search miss cannot establish real-world novelty or absence of usage. No unverified usage claims go to site data. Records remain provisional until independently read.

Budget: one session, at most 60 minutes; no external-source acquisition, dictionary import, schema or site changes. Stop with a compact source-to-catalog gap map and a precise next verification step for each construction. Preserve negative findings. Verify the literal extraction and comparison with a small reproducible standard-library command; run frontier validation. Integrate evidence through a PR and record a journal summary and delta.
