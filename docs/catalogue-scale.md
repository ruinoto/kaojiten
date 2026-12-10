# Catalogue growth checks

The owner clarified on 10 December 2026 that entries need not fit above the fold:
“Keep exact copy and reachability; nothing else gates scale-up.”

`tests/browser.cjs` compares the document’s entry IDs with the generated catalogue,
scrolls to the final entry, and checks exact clipboard output for every entry in
both locales at 320, 390 and 1440 pixels. Sparkle and provenance filtering compare
actual IDs with the matching catalogue records, so additional matching faces do
not invalidate a fixed expected count. No catalogue-size ceiling or above-fold
row count is asserted.

The existing typography, alignment and interaction checks remain independent of
catalogue length. Historical journal descriptions remain unchanged.
