text = input("Enter text: ")

letters = 0
digits = 0
spaces = 0

for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1

print("Upper:", text.upper())
print("Title:", text.title())
print("Letters:", letters)
print("Digits:", digits)
print("Spaces:", spaces)
