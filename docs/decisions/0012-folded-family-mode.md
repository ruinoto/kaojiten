# Optional folded family view

The list repeats a family's base for every effect variant. The family view hides
all but the selected matching entry and exposes a compact numbered chip strip.
Each chip has the paired full entry name as its accessible label and tooltip.
The existing entry DOM keeps details, sense anchors, copy and performance behavior
in one place; the common specimen grid fixes the base position across variants.

This bounded slice remains opt-in through `view=family`. The list and matrix
remain available. It introduces no autoplay and thus remains still by default
and under reduced motion. Search counts continue to count matching entries,
while the family view displays one selected match for each family. A chip choice
lasts until it ceases to match; entry anchors select the addressed variant.

Default folding, autoplay, an intensity scrubber and revised density acceptance
remain on the broader folded-family-rows claim.
