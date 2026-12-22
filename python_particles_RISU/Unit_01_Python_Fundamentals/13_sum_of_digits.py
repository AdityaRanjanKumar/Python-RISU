num = int(input("Enter a positive number: "))
total = 0
digits = 0

if num == 0:
    digits = 1
else:
    while num > 0:
        d = num % 10
        total += d
        digits += 1
        num //= 10

print("Digits:", digits)
print("Sum of digits:", total)
