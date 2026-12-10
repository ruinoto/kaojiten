# Kaomoji as vernacular: what Dot's reading changes, and what checked out (10 December 2026)

Dot's research note ([verbatim](2026-12-10-exchange/1216-chatgpt-kaomoji-as-vernacular.md)) argues
that kaomoji are a Japanese digital vernacular (registers, pragmatics, irony, change over time), not a
set of cute symbols sorted by emotion. This entry records what that changed in the model, and which of
its factual claims were checked against sources.

## What we believed, and what changed it

- **Believed:** an entry is a face with one meaning.
  **Changed:** an entry is still the face, but with several senses beneath it, each optionally scoped
  (register, community, era, age), each claim carrying its own evidence. Constructed examples may
  illustrate a sense but never establish who uses it or when. Unverified claims stay unpublished;
  disagreements are separate attributed claims. (Owner's direction, 12:19; recorded as the model for
  the fixed-sentence comparison task.)
- **Believed:** comparison means holding the face fixed and varying its effects.
  **Changed:** the same aligned comparison also works rotated: hold a sentence fixed (そうなんだ) and vary
  the face. One generator, two axes. *Hypothesis, untested:* the rotated view makes register
  differences legible at a glance. *Falsification test:* if readers cannot tell the five そうなんだ rows
  apart without reading the glosses, the view adds nothing over a list.

## Checked claims

| claim in Dot's note | provenance | verdict |
|---|---|---|
| Wakabayashi's (^_^) on ASCII-net, 20 June 1986 | primary: his own page, deafcomic.jp/Others/FaceMark.html | **date confirmed (20 June 1986, no time given).** He used it as a sign-off where posts ended with a name or handle; few readers saw it as a face. A later secondary article (BestTimes via Excite, citing his page) gives **2 June** instead: record as a separate attributed claim, not a correction. |
| Simeji 2025: ^_^ first in Japan, readable as greeting or as sarcasm/light provocation | secondary: Web担当者Forum, 17 Oct 2025, https://webtan.impress.co.jp/n/2025/10/17/50235 (in-app survey of Simeji users, 23–30 Sep 2025, 17,982 valid responses) | **confirmed as reported.** A commercial survey of one keyboard's users, not a population sample. |
| Simeji: ^_^ means 圧・皮肉 at 15–28, 挨拶・ツッコミ at 29–45, 感謝・誠実さ at 46–60 | none located | **unverified; do not publish** until the original press release is read. |
| CAO dataset of 10,000+ kaomoji, BSD licence | IEEE DataPort, doi 10.21227/47f4-kc44; AAAI-10 paper, doi 10.1609/aaai.v24i1.7715 | dataset exists; it was **gathered from many web dictionaries**, so bulk import would be the scraped-dictionary content the brief excludes. Licence not confirmed. Adopt the parts model (eyes, mouth, borders, additional areas) by citation only. |

Not checked yet: the 国立国語研究所 2002 forum report, the 2008 and 2017 J-STAGE papers, 原田 2004, and
the Simeji 2026 figures. Each needs reading before any claim from it is published.

## Kept open

- Copyright line: short attested examples with citation are fine; collections (夢の顔文字王国 and the
  like) are not copied.
- Scope stays on kaomoji and their attached effects (ｸﾞｯ, ﾖｼｯ). 打ちことば at large is a later question.
