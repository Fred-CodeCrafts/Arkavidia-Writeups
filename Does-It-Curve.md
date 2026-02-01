# Does It Curve

## Protocol

The challenge implements an Elliptic-Curve Diffie-Hellman-style stream cipher:

- `C1 = [k]G`
- shared secret = `[k]Q`
- shared x-coordinate becomes the secret used in the stream derivation
- SHA-256 generates the keystream

## Solver direction

The server public key and ciphertext information must be inspected together with the curve parameters. The private scalar or a related key-recovery weakness is the target. Once a shared x-coordinate is recovered, the keystream is generated as:

```python
sha256(shared_x_16_bytes + counter_4_bytes)
```
