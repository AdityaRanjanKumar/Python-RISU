num = int(input("Enter a number: "))
temp = num
digits = 0

while temp > 0:
    digits += 1
    temp //= 10

temp = num
total = 0
while temp > 0:
    d = temp % 10
    total += d ** digits
    temp //= 10

if total == num:
    print("Armstrong number")
else:
    print("Not Armstrong")
