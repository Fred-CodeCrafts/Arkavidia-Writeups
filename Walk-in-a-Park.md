# Walk in a Park

## Server behavior

The Sage program creates a supersingular walk over an elliptic curve in `GF(PRIME**2)` and extends it to `GF(PRIME**4)`.

For each submitted integer, it converts the integer to a fixed-length binary preimage and applies 2-isogenies. The server requires:

```python
assert len(set(hs)) == 1
assert len(w0 & w1) == 67
assert len(w0) >= bit_lens[0] - msg_cnt
assert len(w1) >= bit_lens[1] - msg_cnt
```

## Cryptographic task

The solver must find two distinct binary strings whose walks:

1. converge to the same `j` invariant;
2. share exactly 67 `j` invariants;
3. satisfy the minimum walk-size constraints.

The local source does not include the live server transcript or a valid pair, so no concrete key is claimed here.
