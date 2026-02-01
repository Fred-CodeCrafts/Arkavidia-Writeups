# Delusion

## Server

The server sends ten rounds of:

- RSA modulus `N`;
- exponent `e`;
- most-significant chunk `z1`;
- least-significant chunk `z2`;
- ciphertext `c`.

The private exponent is generated as:

```python
e = inverse(d, l)
```

## Partial-key attack

The server reveals:

```python
z1 = d >> (dbits - msb_bits)
z2 = d & ((1 << lsb_bits) - 1)
```

The task is to reconstruct candidates for `d` and recover the corresponding factorization or plaintext for each round.
