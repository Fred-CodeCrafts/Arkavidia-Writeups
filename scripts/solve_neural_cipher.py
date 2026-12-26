#!/usr/bin/env python3

import base64
import marshal
import pathlib
import zlib

import numpy as np


def decode_pyc(pyc_path: pathlib.Path):
    data = pyc_path.read_bytes()

    code = None
    for offset in range(64):
        try:
            candidate = marshal.loads(data[offset:])
        except Exception:
            continue
        if hasattr(candidate, "co_consts"):
            code = candidate
            break

    if code is None:
        raise RuntimeError("No marshal code object found")

    payload = None
    for constant in code.co_consts:
        if isinstance(constant, bytes):
            payload = constant
            break
    if payload is None:
        raise RuntimeError("No obfuscated byte payload found")

    for _ in range(500):
        reversed_base64 = base64.b64decode(payload[::-1], validate=False)
        decompressed = zlib.decompress(reversed_base64)
        text = decompressed.decode("ascii", "ignore")

        marker = "b'"
        start = text.find(marker)
        if text.startswith("exec") and start >= 0:
            end = text.find("'", start + 2)
            payload = text[start + 2:end].encode("ascii")
            continue

        return text

    raise RuntimeError("Decoding chain did not reach plaintext source")


def invert_upper_triangular_mod256(
    weights: np.ndarray,
    encrypted: np.ndarray,
):
    n = weights.shape[1]
    plaintext = np.zeros(n, dtype=np.uint8)

    for i in range(n - 1, -1, -1):
        value = int(encrypted[i])
        for j in range(i + 1, n):
            value -= int(weights[i, j]) * int(plaintext[j])

        diagonal = int(weights[i, i])
        inverse = pow(diagonal, -1, 256)
        plaintext[i] = (value * inverse) % 256

    return plaintext


def main():
    base = pathlib.Path(__file__).resolve().parent.parent
    artifact_dir = base / "artifacts" / "Neural-Cipher"

    decoded_source = decode_pyc(artifact_dir / "chall.pyc")
    print("Decoded source length:", len(decoded_source))

    weights = np.load(artifact_dir / "weights")
    with (artifact_dir / "output").open("r", encoding="ascii") as handle:
        encrypted = np.array(
            [int(line.strip()) for line in handle if line.strip()],
            dtype=np.uint8,
        )

    plaintext = invert_upper_triangular_mod256(weights, encrypted)
    print("Recovered bytes:", bytes(plaintext.tolist()).decode("ascii"))


if __name__ == "__main__":
    main()
