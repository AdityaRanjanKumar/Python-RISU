class UPI:
    def pay(self, amt):
        print("Paid", amt, "via UPI")

class Card:
    def pay(self, amt):
        print("Paid", amt, "via Card")

class Cash:
    def pay(self, amt):
        print("Paid", amt, "via Cash")

def checkout(method, amt):
    method.pay(amt)

checkout(UPI(), 500)
checkout(Card(), 1200)
checkout(Cash(), 250)
