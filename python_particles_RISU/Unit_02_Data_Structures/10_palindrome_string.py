s = input("Enter word or phrase: ")
clean = s.strip().lower().replace(" ", "")

if clean == clean[::-1] and len(clean) > 0:
    print("Palindrome")
else:
    print("Not palindrome")
