num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
biggest = a if a > b else b
print("Greater number:", biggest)
