items = [("Pen", 15.5), ("Book", 120.0), ("Bag", 550.25)]
total = 0

print("Bill No: {:03d}".format(7))
for name, price in items:
    print(f"{name:<10}{price:>8.2f}")
    total += price

print("Total: %.2f" % total)
