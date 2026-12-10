# 顔字典 / Kaojiten

A bilingual type specimen for kaomoji: compare a gesture, copy its exact characters, inspect its anatomy, and optionally play a brief performance.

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

Font downloads are committed WOFF2 subsets of Noto Sans JP, Noto Sans, Noto Sans Arabic, Noto Sans Symbols 2 and Noto Sans Mono, with OFL licenses. Original TTFs stay in `vendor/fonts/` as offline regeneration inputs and never ship. The build emits exact `unicode-range` declarations and enforces coverage and a 400,000-byte font budget using a hash-verified cmap manifest. Browser checks also verify actual rendered fonts across the page and dynamic UI repertoire.

After changing text, regenerate and verify subsets (editing tools only; the site build remains stdlib-only):

```
python3 -m pip install -r .agents/skills/kaojiten-verify-glyphs/scripts/requirements.txt
python3 .agents/skills/kaojiten-verify-glyphs/scripts/subset_fonts.py
python3 build.py --dev
python3 .agents/skills/kaojiten-verify-glyphs/scripts/subset_fonts.py --check
```

The generator uses committed local originals, retains shaping tables and weight variations, and writes a coverage manifest from the saved subset cmaps. CI checks the actual cmaps and byte-identical regeneration. `CHROMIUM_PATH` may select a local Chromium for browser tests.
