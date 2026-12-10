# Code Point Locks

Context: Editors can normalize similar-looking text.

Decision: Lock every glyph to its exact hexadecimal code points.

Why: Visual similarity is insufficient for copying.

Consequences: Intentional glyph changes require an explicit lock update and clipboard test.
