num = int(input("Enter a number: "))
orig = num
rev = 0

while num > 0:
    d = num % 10
    rev = rev * 10 + d
    num //= 10

print("Reversed:", rev)
if rev == orig:
    print("Palindrome")
else:
    print("Not palindrome")
