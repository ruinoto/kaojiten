# A literal base is not yet a morphological base

2026-12-10. Outcome: bounded investigation complete; provisional observations,
not source-confirmed language claims or checked factual lexicon records.
Registration and finite budget: [registration.md](registration.md).
All locators below refer to source commit
`d8db0b70cff008b7b9bf779757aa372287f9c0c3`.

## What changed

Prior belief, recorded in `docs/journal/2026-12-10-kaomoji-in-context.md:47-50`:
the current prefix/base/suffix convention might directly implement the reported
原形 plus 付属要素 model. The verbatim exchange supplies a counterexample to that
implementation equivalence, without establishing the reported linguistic claim.

| Candidate | Located evidence and standing | Current representation | Cheap falsification / next question |
| --- | --- | --- | --- |
| Internal cheek insertion | Exchange `1240-chatgpt-kaomoji-in-context.md:410-419` contrasts `(´ω｀)` and `(///´ω｀)`; the attributed narrowing of interpretation remains relayed and unverified. | Our string measurement: the marked form contains the unmarked form zero times. `build.py:38,43` requires exactly one literal base and splits around it. `catalog.py:31-35,41` composes prefix/suffix effects only. These two full faces cannot share the unmarked face as the current family base. Neither is among the 16 pinned entries. | Read the cited 日根野谷衣里 thesis before asserting a cheek function or semantic contrast. Independently replay the substring comparison. A smaller shared substring could pass, but would redefine the family base; separate families can preserve both exact strings now. |
| Combining constituents inside a face | Exchange `1240-chatgpt-kaomoji-in-context.md:396-402` lists `(  ･᷅-･᷄ )` and `⌒ ͜ ⌒`; their interpretation and author attribution remain relayed. | Our Unicode measurement identifies U+1DC5/U+1DC4 on the first string and U+035C on the second. Neither exact string is catalogued. Existing `data/families/gattsu-pose.toml:5-13` already contains U+0300/U+0301, while `catalog.py:22-28` guards combining boundaries. Absence is a repertoire gap, not evidence that all combining marks are unsupported. | Preserve the full strings and code-point locks; inspect the actual target-font rendering before assigning visual parts. A nonzero combining class does not establish grapheme extent, eye role or reliable appearance. |
| Width and space as structure | `docs/journal/2026-12-10-hyperdensity.md:16-22,33-34,67` relates AA to MS Pゴシック widths and proposes a reference-AA alignment test. The first two are attributed source reports; the last is a proposed test. | Pinned `assets/style.css:2` sets specimen `white-space:pre`, zero letter spacing, and BIZ first in the font stack; code-point locks retain spaces. These are present mechanisms, not a measured guarantee that a multi-line AA aligns or every glyph comes from BIZ. | Render one freely reusable, pinned reference AA at declared viewport, font load state and text size; compare alignment. No browser width measurement was performed in this investigation, so the journal's test remains unknown. |

The narrow structural gap is **insertion within the base**, not simply missing
prefix/suffix effects. The exchange's ten reported part classes (lines 429-444)
include cheeks, eyes, nose, mouth, forehead, ears, outline and dialogue; current
performance parts are only prefix, face, arm and suffix (`catalog.py:51-52`).
Their classifications should not be silently equated. No schema was changed and
no external source was consulted. This preserves the existing `base-form-parts`
claim's verification question rather than treating the exchange as authority.

## Reproduction and limits

Run `python3 research/typography-and-glyphs/journal-glyph-structure/probe.py`
from any directory in this clone. It reads the frozen commit using `git show`,
asserts each specimen occurs in the verbatim exchange, and emits
[observations.json](observations.json). Its counts describe seven TOML families
and sixteen entries at that pin only; they are not journal or language coverage.
The code-point report is not a font, usage or semantic verification. The output
was reproduced locally; independent scrutiny is required before promoting it to
a checked lexicon record.

No further source hunt or production implementation is started by this note.
The completed result is the located representational distinction, with the
external linguistic and visual questions explicitly left unverified.
