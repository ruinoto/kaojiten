# Ltr Isolation

Context: The Arabic waw participates in bidirectional layout.

Decision: Isolate specimen text as LTR without adding controls to data.

Why: Layout metadata must never enter copied strings.

Consequences: Range tests verify punctuation, waw and effects in visual order.
