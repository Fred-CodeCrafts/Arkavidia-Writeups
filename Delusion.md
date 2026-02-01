# Delusion

## Observed challenge behavior

The server performs ten rounds. Each round sends:

- `N`
- `e`
- `z1`
- `z2`
- `c`

The target plaintext is a random SHA-256 digest, and the server uses RSA encryption with a deliberately reconstructed private exponent candidate.

## Key observations

The private exponent `d` is generated as:

```python
e = inverse(d, l)
```

where `l` is derived from `p`, `q`, `h`, `u`, and `v`. Only the most significant and least significant chunks of `d` are disclosed:

- `z1 = d >> (dbits - msb_bits)`
- `z2 = d & ((1 << lsb_bits) - 1)`

The challenge therefore becomes a partial-key recovery problem followed by RSA decryption.
