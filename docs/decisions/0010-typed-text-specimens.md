# Typed-text specimens

Context: Large proportional specimens misrepresent the typed-text appearance of kaomoji.

Decision: Put vendored, subset BIZ UDGothic first in the specimen stack, retain missing-glyph fallbacks, and use 16–18px phone text with a 22px desktop ceiling. Keep headings near body size and compact spacing. Preserve the aligned prefix/base/suffix comparison.

Why: Fixed half-width ASCII and full-width Japanese characters reproduce the monospaced gothic reference-page convention.

Consequences: Browser tests inspect actual fonts per specimen character, ASCII advances, sizes and mobile widths. BIZ UDGothic joins the existing 400,000-byte font budget.
