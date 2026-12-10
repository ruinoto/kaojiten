# Vendored font fallbacks

Context: Noto Sans JP does not cover the Arabic waw or every required mark and symbol.

Decision: Bundle full unmodified JP, Latin, Arabic, Symbols 2 and Mono Noto fonts with their OFL licenses. Use content-hashed local font URLs.

Why: Rendering must not depend on installed fonts or a font service; full fonts support later editorial additions.

Consequences: Initial font downloads are larger than subsets. Browser checks inspect actual font runs, including waw and sparkle glyphs. A future subset must include its reproducible script.
