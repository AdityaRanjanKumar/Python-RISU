def final_price(price, discount=0, tax=5):
    after_disc = price - (price * discount / 100)
    return after_disc + (after_disc * tax / 100)

print(final_price(200))
print(final_price(500, 10))
print(final_price(1000, tax=18, discount=5))
