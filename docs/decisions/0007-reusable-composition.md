# Reusable composition

Context: Copy-pasted variants hide which effects produced a glyph.

Decision: Store named effect parts and declare compositions; retain the explicit glyph and code point lock as independent assertions. Print candidate combinations before a human selects additions.

Why: Effects can be recombined without losing editorial control or exact characters.

Consequences: The compiler rejects unknown effects, unsafe part boundaries and mismatched locks. Existing source entries remain readable without executing the generator.
