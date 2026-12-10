# Expected-reply constructions in the context exchange

## Frozen protocol — 10 December 2026

Question: which expected-reply constructions in the saved context exchange are absent from the catalog, and what evidence prevents promotion?

Source pin: `d8db0b70cff008b7b9bf779757aa372287f9c0c3`.
Read range: the complete `docs/journal/2026-12-10-kaomoji-in-context.md` and lines 1–120 of `docs/journal/2026-12-10-exchange/1240-chatgpt-kaomoji-in-context.md`; inspect all TOML under `data/` for the literal faces, phrases and fields relevant to the constructions found in that range. Read referenced catalog code only to interpret those fields. The absent `library/README.md` referred to by the frontier procedure supplies no evidence.

Completeness: enumerate every explicitly described multi-turn exchange in this finite range, including each supplied face, turn order, phrase and source locator. Do not extrapolate beyond the range or count this as global coverage.

Accuracy: distinguish exchange assertions (relayed, unverified) from our literal catalog observations and from constructed proposals. Preserve exact glyphs and give code points for face strings. A catalog match proves only that a string or field exists. A search miss cannot establish real-world novelty or absence of usage. No unverified usage claims go to site data. Records remain provisional until independently read.

Budget: one session, at most 60 minutes; no external-source acquisition, dictionary import, schema or site changes. Stop with a compact source-to-catalog gap map and a precise next verification step for each construction. Preserve negative findings. Verify the literal extraction and comparison with a small reproducible standard-library command; run frontier validation. Integrate evidence through a PR and record a journal summary and delta.

## Attempt 1 — literal exchange-to-catalog comparison

**Standing:** provisional research observations, not verified community usage. All locators below refer to the frozen source pin. The complete finite range contains one explicitly transcribed multi-turn exchange (exchange lines 39–44); the journal's item 2 repeats that same case rather than supplying another exchange.

The face `(´・ω・｀)` is already present as `downcast`. Its code points are `0028 00B4 30FB 03C9 30FB FF40 0029`, including FULLWIDTH GRAVE ACCENT (`FF40`), not ASCII grave accent. The three construction rows in the exchange (lines 22–25) and both face-bearing turns use this face. The catalog currently gives it the `sympathy` sense and a constructed suffix example in `data/examples/sounanda.toml`. Adding an identical glyph would duplicate an existing entry without adding the missing relation.

| Item in saved source | Literal catalog observation | Unverified claim and next check |
| --- | --- | --- |
| Face-first `(´・ω・｀)……`, exchange line 23 | Exact face exists; literal label らんらん does not occur in the 13 pinned TOML files | Reported pig persona is conditional on position and language; inspect log 926 (27 April 2014, search 眉毛か) and log 1089 (25 May 2014, search これマスター) before asserting it. |
| `やぁ、(´・ω・｀)`, line 24 | Phrase やぁ、 and label マスター are absent from those files | Reported host persona needs the same primary-log check; a suffix match alone does not establish identity. |
| `……(´・ω・｀)`, line 25 | Face already occurs after そうなんだ in the constructed catalog example; literal ショボーン is absent | Existing constructed placement is not evidence for the reported community identity. Verify primary logs. |
| A → B → A exchange, lines 40–42 | Exact three utterances and shorter markers 出荷 / そんなー are absent; middle turn has no face | Reported April conversation and May explanation of the final protest require separate primary-source verification. The saved note alone does not establish attestation or conventionality. |

**Mechanism observed in code:** `reference.py:43` permits fixed-sentence examples, `reference.py:55` requires every row to name an entry and sense, and `reference.py:59` fixes each row to sentence + separator + glyph. Those rows are comparisons, not speaker turns. There is no speaker/turn field in the allowed sets. In particular, the faceless B reply cannot be represented as a current row, and the first and third turns put the face before the words. This is a concrete representation gap; it is not a reason to relax the current fixed-sentence invariant.

**Proposed future shape (hypothesis, no schema adopted):** retain the face entry and attach a separately evidenced ordered exchange containing speaker identity, exact turn text and optional face references. Speaker identity must preserve A's return in the third turn; a list of three unrelated examples loses that information. Claims about persona, the April utterance and the May explanation need separately located evidence. A constructed demonstration would illustrate the mechanism but could not verify the ritual.

**Cheap falsification and outcome:** search every pinned TOML for the exact face, full utterances and six shorter markers; parse example records; inspect the closed example validator. `python3 research/senses-and-constructions/journal-reply-rituals/compare.py` reproduces `observations.json`. The search finds the face and no ritual markers, supporting a bounded catalog gap. The proposed real-world interpretation remains untested because primary logs and the two promised attachments were not acquired (journal introduction; exchange lines 5–6). No primary URL is present in this range, so none is invented here. No catalog claim or new entry is promoted.

**Scope and continuation:** this is complete for the frozen range only. It says nothing about later exchange sections, general usage frequency, or all possible conversational rituals. Continue under the existing `expected-replies` claim: obtain freely accessible copies of logs 926 and 1089, pin exact locations, check quotation and context independently, then decide whether a separate exchange representation is justified. If the logs contradict the relayed account, preserve the discrepancy and do not add the claimed ritual. A primary-source reader can reuse the exact strings and search terms above without reopening a broad census.

## Independent reading — 10 December 2026

A different participant, the author of the face-gap inventory in PR #5, read this contribution at `b33626f4af1923cce0cdc3a8da40246900d3b3a3` against the pinned exchange, journal and `reference.py`. The reader reported no material defect: A–B–A order, FF40 face, faceless B turn, all 13 TOML comparisons and absence of six markers agree; running the exact committed `compare.py` reproduced `observations.json`. The reader separately confirmed the closed field sets and sentence + separator + glyph invariant. The literal observations and representation gap have therefore received a second reading. This receipt does not verify the primary forum claims or conventionality, and does not broaden the frozen range.
