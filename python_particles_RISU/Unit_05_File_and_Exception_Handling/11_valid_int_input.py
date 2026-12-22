while True:
    try:
        n = int(input("Enter a whole number: "))
        break
    except ValueError:
        print("Invalid number, try again")

print("Square:", n * n)
