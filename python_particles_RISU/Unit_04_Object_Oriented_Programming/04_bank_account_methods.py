class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amt):
        self.balance += amt

    def withdraw(self, amt):
        if amt > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amt

    def __str__(self):
        return f"{self.owner}: Rs. {self.balance}"

acc = BankAccount("Ravi", 1000)
acc.deposit(500)
acc.withdraw(300)
print(acc)
