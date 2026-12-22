class Discount:
    def __init__(self, percent):
        self.percent = percent

    def __call__(self, price):
        return price - (price * self.percent / 100)

festive = Discount(15)
print("1000 after 15% off:", festive(1000))
print("2500 after 15% off:", festive(2500))
