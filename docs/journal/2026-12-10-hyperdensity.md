# Hyperdensity: the principle in Japanese practice and outside it, and what it means for Kaojiten (10 December 2026)

The owner asked for the site to be redesigned around density: not overloading, but squeezing more
information into the same space instead of spreading it over pages, as a functional part of a
hypermodern design. A first survey drew only on English-language writing; the owner judged it
western-biased. This entry sets the Japanese lineages first and the others second, and keeps each claim
with its provenance: **primary** (the maker's own text), **secondary** (a report of it), or
**hypothesis** (ours, untested).

## What we believed, and what changed it

1. **Believed:** density is borrowed from western information design and cyberfuturism (Tufte, the
   Bloomberg Terminal, The Designers Republic).
   **Changed:** Japanese practice has its own, older lineages for the same principle, closer to how
   kaomoji are actually typed and read (below). The western sources become corroboration, not the base.
2. **Believed:** the authentic kaomoji face is a fixed-width Japanese gothic (MS ゴシック), so the
   specimen should use BIZ UDGothic.
   **Changed:** 2ch ASCII art assumed the character widths of **MS Pゴシック**, the proportional
   variant, and BIZ UD Pゴシック is drawn to nearly match those widths (secondary: ピクシブ百科事典,
   article "AA"). The specimen face should be **BIZ UDPGothic**. *Falsification test:* render a known
   multi-line 2ch AA in BIZ UDPGothic; if its columns do not line up, the claim fails and fixed-width
   returns. *Outcome:* pending.
3. **Believed:** detail is revealed by navigation and interaction.
   **Changed:** both 杉浦康平's diagrams and Bret Victor's *Magic Ink* put the whole field on one plane
   and reveal detail in place; interaction is the last resort.

## Japanese lineages

| principle | source | provenance | what it says |
|---|---|---|---|
| Readings are the index | Microsoft Japan, 「日本語入力 (IME) の知っておくと便利な機能 (5)」, 13 Mar 2017, https://blogs.windows.com/japan/2017/03/13/jpimetips5/ | primary | Kaomoji are entered by converting a reading: かお or かおもじ, or a word for a feeling or action (びっくり). In their usage data (´・ω・\`) ranked first under かお, and also under しょぼん and しょぼーん. Over 1,000 kaomoji are registered in the Windows 10 IME. |
| The candidate window is the dense interface | lifehacker.jp, 2010, on Google 日本語入力 | secondary | Converting かおもじ lists about 500 kaomoji as candidates; words such as しょぼーん or おわた add kaomoji to the candidates. |
| Kaomoji live in the typeface's widths | ピクシブ百科事典, "AA" | secondary | 2ch AA presupposed MS Pゴシック's particular widths; its decline followed mobile screens that could not reproduce them; BIZ UD Pゴシック nearly matches the widths. |
| The square, set solid | W3C JLREQ (authored in Japanese, based on JIS X 4051), https://www.w3.org/TR/jlreq/ ; 小林敏, 「日本語組版の常識を見直す」, JEPA, 4 Mar 2025 | primary | Japanese text sets square, full-width bodies solid (ベタ組); アキ組, ツメ組 and proportional setting are the departures. Half-width ASCII inside kaomoji is a deliberate break from that grid. |
| Many readings on one plane | 杉浦康平, ダイアグラムと時間地図 (NDL record R100000002-I025777041) | secondary (publisher's description) | Vast data about space and cities diagrammed and compressed onto a single plane. |
| Grid and variation; noise as subject | 武蔵野美術大学美術館・図書館, 「杉浦康平 デザイン・コスモス」 method list | primary (museum's own classification) | Methods include グリッド構造とバリエーション, ノイズを主役にすえる, and 他メディアの組版・編集・校正記号などを取り込む. |
| Many things, compartmented, in one frame | 榮久庵憲司, 『幕の内弁当の美学』, ごま書房 1980 (NDL 000001482014); English edition *The Aesthetics of the Japanese Lunchbox*, MIT Press | secondary (publisher's description; book not yet read) | "Lunchbox theory": variety held in a fixed frame; chopsticks stroll through a meal as a remote browses channels. |
| Equal compartments keep each thing distinct | MLIT multilingual database, 松花堂弁当 | primary (government text) | A square box divided into four equal parts; the compartments keep each dish's flavour separate while presenting them together. |
| Scanning is a trained skill | Internet Watch (やじうまWatch), 2 Feb 2018 | secondary | Reports a translation vendor's argument that Japanese readers are used to scanning large amounts of visual information, citing supermarket flyers; Internet Watch notes the vendor's commercial interest. |
| Thin pages read as lonely | Japan Times, via Boing Boing, 5 Jan 2026 | secondary | A minimal redesign test for LIFULL HOME'S lowered engagement and was reverted; designers report minimal sites called "too sabishii". |
| The counterweight: emptiness, not minimalism | 原研哉, 『白』; his yanagiba / Zwilling knife distinction as reported by a design blog | secondary | Emptiness is a vessel the user fills, distinct from simplicity that removes ambiguity. Density and emptiness coexist: the bento's compartments are full, the frame is not. |

Searched for and not found in a citable form: a Japanese design text on 一覧性 (at-a-glance
completeness) as a principle. Kept open.

## Corroboration from outside Japan

| principle | source | provenance |
|---|---|---|
| Density as added dimensions; micro/macro readings; small multiples; least effective difference; multifunction elements | Tufte, *Envisioning Information* (1990) and *The Visual Display of Quantitative Information* | primary |
| Information software is graphic design; context-sensitivity first, interaction last | Bret Victor, *Magic Ink* (2006), https://worrydream.com/MagicInk/ | primary |
| At-a-glance overload as the point; predictability makes density navigable | Bloomberg UX writing (Launchpad, 2017; "Consistency", 2020) | primary |
| Japanese script as techno-future signal, often meaningless ("Wasu" on Work Buy Consume Die) | The Designers Republic; V&A catalogue via Fonts In Use | secondary |
| Data as material: density compressed into minimum space, with precision | 池田亮司, *datamatics* (from 2006) | secondary |

The Designers Republic is the negative lesson: Japanese used as ornament. Kaojiten uses Japanese only
as data.

## What it means for Kaojiten

Each principle becomes a mechanism with a test, through `kaojiten-capture-idea` and `kaojiten-design`.

| mechanism | lineage | test |
|---|---|---|
| `yomi` readings on every entry; search behaves as a numbered candidate strip (1–9 copies) | IME conversion | typing しょぼーん lists the matching faces first; a number key copies exactly |
| Build also emits IME dictionaries (Google 日本語入力 and MS-IME formats) from the same data | IME conversion; Dot's note on the Vector dictionaries | each generated file imports; every entry appears under its readings |
| Specimens in BIZ UDPGothic, at text size | 2ch / MS Pゴシック widths | the face measured in the browser is BIZ UDPGothic; a reference AA aligns |
| One page per locale; the whole lexicon as one field; detail expands in place | 杉浦's single plane; micro/macro; *Magic Ink* | every entry visible at 1440×900; no navigation to read an entry |
| Families as equal-celled matrices (effect × intensity), base face fixed | 幕の内 / 松花堂 compartments; grid and variation; small multiples | the base face sits at the same x in every cell |
| Variation marked by the smallest legible contrast | least effective difference | the varying part is distinguishable in a grayscale screenshot |
| One element does several jobs: the specimen copies, links, filters by part, marks the diff | multifunction; 杉浦's use of proofreading marks | tapping the و filters to faces with that arm |
| Fixed column positions across views | Bloomberg predictability | column x positions identical between list and matrix |
| Japanese never as ornament | the tDR lesson | lint: every Japanese string is paired data |
| An empty frame around full cells | 原研哉 on emptiness | margins outside the field, none inside it |

Correction for the running design task: the specimen typeface is **BIZ UDPGothic**, not BIZ UDGothic.
