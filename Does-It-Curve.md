# Does It Curve

## Encryption construction

The local implementation uses an EC scalar-multiplication routine and derives a stream cipher key from the x-coordinate of the shared point.

Encryption:

```python
C1 = scalar_multiplication(k, G)
kQ = scalar_multiplication(k, public_key)
shared_x = kQ[0]
```

The keystream is:

```python
sha256(shared_x_16_bytes + counter_4_bytes)
```

The plaintext is XORed with this stream.

## Solver direction

Recovering the private scalar or the ephemeral scalar permits construction of the shared x-coordinate. Once the x-coordinate is known, the keystream is deterministic and the ciphertext is recoverable.
