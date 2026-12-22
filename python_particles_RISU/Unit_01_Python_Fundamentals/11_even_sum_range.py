n = int(input("Enter n: "))

total = 0
for i in range(2, n + 1, 2):
    total += i

print("Sum of even numbers:", total)

print("Countdown:")
for i in range(n, 0, -1):
    print(i, end=" ")
print()
