# Crappy Polls

## Django login parameter abuse

The login view validates only:

```python
len(request.POST) != 3
```

and

```python
not any(data in (...) for data in request.POST)
```

It should require the exact expected keys. Instead, it copies every key except `csrfmiddlewaretoken` and `password` into `User.objects.filter(**username_param)`.

This allows a request to filter the `User` model with fields in addition to `username`.

## Protected key generation

The status API exposes:

```python
if profile.is_premium:
    key_identifier = (
        profile.user.username
        + os.getenv("DJANGO_SECRET_KEY", "secret-salt")
    )
    hash_result = hashlib.sha256(key_identifier.encode()).digest()
    for _ in range(3000000):
        hash_result = hashlib.sha256(hash_result).digest()
```

The API only accepts loopback addresses and requests containing `id`.

## Middleware behavior

`Analytics` fetches the request `Referer` when it appears external, so it can be part of an SSRF/referer-analysis chain. The chain is:

1. Find or create a premium profile.
2. Reach the loopback-only status endpoint.
3. Recover the profile-specific activation key.
4. Use the key or other application state to recover the challenge secret.
