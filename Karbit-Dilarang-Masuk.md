# Karbit Dilarang Masuk

## Validation

The input must contain at least:

- one uppercase ASCII letter;
- one lowercase ASCII letter;
- one digit;
- only `\w` characters.

The program calculates:

```python
array = np.array(list(map(ord, input_text)))
sum_value = int(array.sum())
product_value = int(array.prod())
```

Success requires:

```python
sum_value == product_value
isPrime(sum_value)
```
