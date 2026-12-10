# 顔字典 / Kaojiten

A bilingual kaomoji reference. Each locale is one dense page with expandable entries, a family matrix, fixed-sentence comparisons and exact copying.

Python 3.11+ builds offline with the standard library:

```
python3 build.py             # clean committed tree required
python3 build.py --dev       # local iteration
python3 test_build.py
npm ci                      # browser test dependencies only
npx playwright install chromium
node tests/browser.cjs
```

`_site/` is served at the domain root. Claude publishes this output to GitLab Pages at noto.spin.systems from the reported commit. GitHub Actions only verifies; no deployment is configured. `source.json` records the source revision. Builds are deterministic within the Python 3.11 toolchain (Unicode names and search folding use its Unicode database).

See [AGENTS.md](AGENTS.md) for source invariants and the shared skills. Effects and performances are reusable TOML data. Candidate compositions are printed for human selection by `.agents/skills/kaojiten-compose-variants/scripts/compose.py`. Display and clipboard strings never undergo normalization; only search keys do.

Font downloads are committed WOFF2 subsets of BIZ UDGothic, Noto Sans JP, Noto Sans, Noto Sans Arabic, Noto Sans Symbols 2 and Noto Sans Mono, with OFL licenses. Original TTFs stay in `vendor/fonts/` as offline regeneration inputs and never ship. The build emits exact `unicode-range` declarations and enforces coverage and a 400,000-byte font budget using a hash-verified cmap manifest. Browser checks also verify actual rendered fonts across the page and dynamic UI repertoire.

After changing text, regenerate and verify subsets (editing tools only; the site build remains stdlib-only):

```
python3 -m pip install -r .agents/skills/kaojiten-verify-glyphs/scripts/requirements.txt
python3 .agents/skills/kaojiten-verify-glyphs/scripts/subset_fonts.py
python3 build.py --dev
python3 .agents/skills/kaojiten-verify-glyphs/scripts/subset_fonts.py --check
```

The generator uses committed local originals, retains shaping tables and weight variations, and writes a coverage manifest from the saved subset cmaps. CI checks the actual cmaps and byte-identical regeneration. `CHROMIUM_PATH` may select a local Chromium for browser tests.

The build generates GitLab Pages `_redirects` for previous family and entry URLs. `python3 tests/serve.py 3000` serves the output locally with those redirect rules. Native anchor links identify entries, senses and examples. On the page, `/` focuses search, `j`/`k` moves between rows, `c` copies, `p` plays an available performance, and Enter expands.

Senses and attributed claims live with entries; only verified claims are emitted, including in client JSON. Shared examples live in `data/examples/`, with explicit spacing and exact combined text locks. Constructed examples are labelled and cannot be evidence or carry demographic/time metadata. The Simeji survey details were supplied with the task; direct access to the cited report was blocked in the editing environment.

Copy policy and its banned-phrase list live in the localisation skill; `test_build.py` also runs the copy and reference-model tests. CI is pinned to Ubuntu 24.04 for the bundled Playwright version.
