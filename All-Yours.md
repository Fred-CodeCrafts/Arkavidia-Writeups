# All Yours

## Binary behavior

The challenge allocates:

```c
long long *arr = malloc(0x10 * sizeof(unsigned long long));
unsigned long long index = 0;
```

The program then accepts a signed index and performs:

```c
scanf("%lld", &index);
scanf("%lld", &arr[index]);
```

The index range check:

```c
if (index < 0x40000)
```

does not prevent negative indices and does not account for the actual allocation boundary.

## Root cause

This is an arbitrary signed out-of-bounds read/write primitive. In C, `arr[index]` is pointer arithmetic in units of 8 bytes.

If `base` is the heap allocation address:

```text
address = base + (index * 8)
```

Negative indices move before the allocation, and positive indices can move far beyond it.

## Exploitation direction

1. Leak an address using local process memory or a nearby known data structure.
2. Calculate the heap-base delta using the binary's PIE/base address.
3. Use an index such that `arr[index]` writes to the selected target.
4. Target a writable control field or a flag-loading buffer, then redirect execution or force a read of the flag.

The local archive contains `flag.txt`, but its supplied text is `fake{flag}`, indicating the archive is a challenge-development artifact rather than the final live flag.
