# Neural Cipher

## Recovered artifact

The provided file is `dist87/chall.pyc`. A valid code object is found at offset 16.

The code object contains:

- a nested lambda;
- a 3556-byte constant;
- `exec` as one of the code names.

## Obfuscation chain

The 3556-byte constant is decoded repeatedly by reversing the bytes, Base64-decoding, and zlib-decompressing.

At layer 32, the result is Python source rather than another `exec` wrapper.

```python
#!/usr/bin/env python3
import numpy as np

def neural_encrypt(flag_vector, weight_matrix):
    encrypted = (weight_matrix @ flag_vector) % 256
    return encrypted.astype(np.uint8)

def generate_invertible_matrix_mod256(n, max_attempts=1000):
    diagonal_value = np.random.randint(1, 127) * 2 + 1
    matrix = np.diag([diagonal_value] * n).astype(np.int32)

    for i in range(n):
        for j in range(i + 1, n):
            matrix[i, j] = np.random.randint(0, 50)

    return matrix % 256
```

The challenge code seeds NumPy with `np.random.seed(67)`, builds the flag vector, encrypts it modulo 256, and writes:

- `dist/output`;
- `dist/weights` (the NumPy weight matrix).

## Decryption

The weight matrix is invertible modulo 256. The matrix is upper triangular with odd diagonal values, so each diagonal value has an inverse modulo 256.

Back-substitute each row:

```python
import numpy as np

weights = np.load("weights")
encrypted = np.loadtxt("output", dtype=np.uint8)
plaintext = np.zeros(weights.shape[1], dtype=np.uint8)

for i in range(weights.shape[0] - 1, -1, -1):
    value = int(encrypted[i])
    for j in range(i + 1, weights.shape[1]):
        value -= int(weights[i, j]) * int(plaintext[j])

    inv = pow(int(weights[i, i]), -1, 256)
    plaintext[i] = (value * inv) % 256

print(bytes(plaintext.tolist()).decode("ascii"))
```

Because the matrix is generated with the fixed random seed, the supplied weight matrix and output can be processed directly without re-implementing NumPy's random state.

The repository includes the complete solver script:

- [`solve_neural_cipher.py`](./scripts/solve_neural_cipher.py)

Running the solver against the supplied `weights` and `output` files recovers:

```text
ARKAV{m4tr1x_m0dul0_m4yhem_1nv3rt1bl3_n3ur4l_c1ph3r}
```
