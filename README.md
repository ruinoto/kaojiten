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

Fonts are full, unmodified Noto Sans JP, Noto Sans, Noto Sans Arabic, Noto Sans Symbols 2 and Noto Sans Mono from the Google Fonts repository, bundled in `assets/fonts/` with each OFL license. No font network requests occur at build or runtime. Browser checks verify the actual rendered font runs and all exact clipboard strings. `CHROMIUM_PATH` may select a local Chromium for tests.
