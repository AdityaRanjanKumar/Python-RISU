def add_item(item, basket=None):
    """Adds an item to a list without sharing mutable default arguments."""
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add_item.__doc__)
print(add_item("apple"))
print(add_item("banana"))
