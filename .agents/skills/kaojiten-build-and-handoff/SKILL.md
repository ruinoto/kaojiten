---
name: kaojiten-build-and-handoff
description: Use when verifying and publishing a completed source revision. Not when deploying to GitLab or enabling GitHub Pages.
---

1. Run python3 test_build.py and node tests/browser.cjs. Browser tests start their own local server. For a deployment-path change also run `node tests/base-path.cjs`; it builds and checks both root and /kaojiten/.
2. Commit all intended source changes, then run python3 build.py from the clean tree. It uses only the standard library and vendored assets. For a subdirectory deployment use `python3 build.py --base /kaojiten/`; upload the contents of `_site/` at that directory. Root deployment remains the default.
3. The build also emits ime/google.txt (UTF-8), ime/ms-ime.txt (UTF-16LE with BOM), and ime/coverage.json beneath `_site/`. Both dictionaries use declared `yomi`, exact glyphs and the 顔文字 part of speech; no readings are inferred. Inspect the coverage report for entries without readings. Use each application's dictionary import tool to check native acceptance before claiming compatibility; byte-format checks alone are not native import verification.
4. Run checks again against the clean revision and confirm deterministic output and source.json.
5. Integrate functional changes through a PR with CI, exact-head checks and an explicit squash message (frontier/OPERATIONS.md). Raise a publish flag naming the releasable master SHA and material changes. Claude publishes that revision to GitLab Pages. Never emit CNAME or a GitLab CI file.

Touches: `ime_export.py`, `tests/test_ime_export.py`, `build.py`, `test_build.py`, `tests/browser.cjs`, `.github/workflows/check.yml`, `README.md`.

Verification: `test_build.py`, `tests/browser.cjs`; run `python3 test_build.py` and, when applicable, `node tests/browser.cjs`.
