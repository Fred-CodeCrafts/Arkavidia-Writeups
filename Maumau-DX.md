# Maumau DX

## Binary behavior

`Maumau_DX` is a native ELF challenge that presents a rhythm-game menu with a fixed score calculation.

The menu stores a number of remaining chances and offers six song selections.

It then reads:

- Perfect count;
- Great count;
- Good count;
- Miss count;

and computes a grade from the resulting score.

## Useful strings

The binary includes an address leak message:

```text
[v] Selamat! Kamu salah satu orang beruntung yang bisa melihat pesan ini!
Ini hadiah kecil untuk kamu: %p
```

The binary expects a name after the accuracy phase. The exact exploit/flag is not derivable from the string dump alone without the binary control flow or a server transcript.
