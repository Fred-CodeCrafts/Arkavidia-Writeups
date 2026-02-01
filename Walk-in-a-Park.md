# Walk in a Park

## Challenge behavior

The Sage program builds an elliptic curve over `F2 = GF(PRIME**2)` and extends it to `F4`.

For each submitted binary preimage, the server:

1. Creates a 2-isogeny walk.
2. Rejects walks that repeat the previous `j` invariant.
3. Produces a final `j` invariant.
4. Requires both supplied preimages to produce the same final invariant.
5. Requires the symmetric difference or intersection of the walk sets to satisfy the 67-element constraint.

The 67-value hint appears to be derived from the challenge description rather than an arbitrary suffix.
