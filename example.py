def sku(raw):
    if isinstance(raw, str):
        value = raw.strip(" \t\n\r")
        if len(value) == 3 and value.isascii() and value.isdigit():
            return value
    return None


if __name__ == "__main__":
    assert sku(" 007 ") == "007"
    assert sku(7) is None
    assert sku("１２３") is None
    assert sku("7") is None
    print("All examples passed")
