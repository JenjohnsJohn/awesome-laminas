# Awesome Laminas input filters

Keep product codes intact when validating a form.

## Decision

A filter can trim whitespace, while a validator can reject a malformed value. Casting to an integer first would collapse 007 and 7 into the same key. Configure a required InputFilter field with StringTrim followed by an anchored ASCII digit pattern. Keep unknown fields out of the result.

## Reading path

1. [Compose required fields](https://docs.laminas.dev/laminas-inputfilter/)
2. [Select a normalization filter](https://docs.laminas.dev/laminas-filter/)
3. [Compare validation rules](https://docs.laminas.dev/laminas-validator/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def sku(raw):
    if isinstance(raw, str):
        value = raw.strip(" \t\n\r")
        if len(value) == 3 and value.isascii() and value.isdigit():
            return value
    return None

assert sku(" 007 ") == "007"
assert sku(7) is None
assert sku("１２３") is None
assert sku("7") is None
```

## Limitations

Only three ASCII digits are accepted. Match the whitespace policy to your PHP configuration. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
