# Copy From Data

Context: DOM text can include annotations and animation content.

Decision: Copy the exact catalog glyph by entry id.

Why: Clipboard contents remain stable across views and performances.

Consequences: Every entry is checked through browser clipboard readback.
