class Account:
    def __init__(self, balance, pin):
        self.__balance = balance
        self.__pin = pin

    def __check_pin(self, entered):
        return entered == self.__pin

    def get_balance(self):
        return self.__balance

    def set_balance(self, amt):
        if amt < 0:
            print("Balance cannot be negative")
        else:
            self.__balance = amt

    def withdraw(self, amt, entered_pin):
        if not self.__check_pin(entered_pin):
            print("Wrong PIN")
            return
        if amt <= self.__balance:
            self.__balance -= amt
            print("Withdrawn:", amt)
        else:
            print("Low balance")

a = Account(2000, 1234)
a.withdraw(500, 1111)
a.withdraw(500, 1234)
a.set_balance(-10)
print("Balance:", a.get_balance())
