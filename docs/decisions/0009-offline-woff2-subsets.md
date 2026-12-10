# Offline WOFF2 subsets

Context: Full Noto TTFs shipped roughly 16 MB for a small bilingual repertoire. This supersedes the full-font delivery choice in decision 0008.

Decision: Keep original TTFs as repository-only offline inputs. Ship committed WOFF2 subsets, their OFL licenses, and exact unicode-range declarations generated from actual subset cmaps. Derive the repertoire from shared TOML, generated Unicode anatomy labels and generator/browser source characters (including technical ASCII and dynamic UI), and verify all built HTML text and accessible labels. Preserve layout features and variable weights.

Why: The same fallback coverage and exact glyph strings fit within a strict 400,000-byte total font budget without a runtime font service or a non-stdlib site build.

Consequences: Text changes may require offline regeneration using the pinned FontTools/Brotli editing tools. The stdlib build verifies coverage against a SHA-256-bound cmap manifest; CI additionally decodes each actual WOFF2 cmap and checks reproducible regeneration. Browser tests detect system-font fallback across the complete repertoire. No full original font is copied into _site.
