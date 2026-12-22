pin = "1234"
balance = 5000
tries = 0
ok = False

while tries < 3:
    entered = input("Enter PIN: ")
    tries += 1
    if entered == pin:
        ok = True
        break
    print("Wrong PIN")
else:
    print("Card blocked")

while ok:
    print("1.Balance  2.Deposit  3.Withdraw  4.Exit")
    ch = input("Choice: ")
    if ch == "1":
        print("Balance:", balance)
    elif ch == "2":
        amt = int(input("Amount: "))
        if amt <= 0:
            print("Invalid amount")
            continue
        balance += amt
        print("Updated balance:", balance)
    elif ch == "3":
        amt = int(input("Amount: "))
        if amt <= 0 or amt > balance:
            print("Cannot withdraw")
            continue
        balance -= amt
        print("Updated balance:", balance)
    elif ch == "4":
        break
    else:
        print("Invalid choice")
