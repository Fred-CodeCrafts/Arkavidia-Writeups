# Arkavidia 10 Write-ups

These are source-based write-ups prepared from the challenge files and solver artifacts in the local Arkavidia workspace.

## Write-ups

| Challenge | Category | Verified technique |
|---|---|---|
| [Hallucinate](./Hallucinate.md) | Web | LLM prompt-driven SQL injection |
| [Neural Cipher](./Neural-Cipher.md) | Reverse/Python | PYC obfuscation, Base64, zlib, modular matrix inversion |
| [All Yours](./All-Yours.md) | Pwn | Signed heap-array out-of-bounds write |
| [Perpusnas](./Perpusnas.md) | Pwn | Heap overflow and use-after-free |
| [Natnetnote](./Natnetnote.md) | Web | JWT, user tokens, bot/report chain |
| [Crappy Polls](./Crappy-Polls.md) | Web | Django login parameter abuse and protected-key API |
| [Karbit Dilarang Masuk](./Karbit-Dilarang-Masuk.md) | Crypto/Misc | Character-code sum/product and primality |
| [Walk in a Park](./Walk-in-a-Park.md) | Crypto | Isogeny-based hash walk |
| [Does It Curve](./Does-It-Curve.md) | Crypto | Elliptic-curve ephemeral and stream derivation |
| [Delusion](./Delusion.md) | Crypto | Partial RSA private-key recovery |
| [Maumau DX](./Maumau-DX.md) | Pwn/Reversing | Binary state, command parsing, format/accuracy logic |

## Recovered key

Neural Cipher was reproduced from the supplied PYC artifact and matrix files:

```text
ARKAV{m4tr1x_m0dul0_m4yhem_1nv3rt1bl3_n3ur4l_c1ph3r}
```

## Files and scripts

The repository includes the scripts and extracted source artifacts used during analysis:

- [`scripts/`](./scripts/) - disassembly, extraction, scanning, and challenge-specific Python/Sage/Solidity work
- [`artifacts/Neural-Cipher/`](./artifacts/Neural-Cipher/) - `chall.pyc`, encrypted output, and weight matrix
- [`artifacts/Hallucinate/`](./artifacts/Hallucinate/) - database initialization and application source
- [`artifacts/Crappy-Polls/`](./artifacts/Crappy-Polls/) - original challenge archive
- [`artifacts/Pwn/`](./artifacts/Pwn/) - heap challenge sources and the Maumau ELF

## Reproducible Neural Cipher solver

The [Neural Cipher solver](./scripts/solve_neural_cipher.py) decodes the PYC obfuscation chain and recovers the plaintext bytes from `weights` and `output`.

## Scope

Only techniques supported by the local source or extracted artifacts are included. Challenge flags are stated only when the local data contains a recoverable flag.
