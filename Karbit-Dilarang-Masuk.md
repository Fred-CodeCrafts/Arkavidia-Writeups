# Karbit Dilarang Masuk

## Validation logic

The program requires the input to contain:

- at least one digit;
- at least one uppercase ASCII letter;
- at least one lowercase ASCII letter;
- only ASCII word characters.

It then converts the input to an array of character codes, computes:

```python
sum_value = sum(character_codes)
product_value = product(character_codes)
```

Success requires:

```python
sum_value == product_value
sum_value is prime
```
