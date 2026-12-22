total = 100
total += 50
total -= 20
total *= 2
total //= 3
print("Total:", total)

num = int(input("Enter a number: "))
print("Between 10 and 50:", num >= 10 and num <= 50)
print("Less than 10 or greater than 50:", num < 10 or num > 50)
print("Not equal to 25:", not (num == 25))

word = input("Enter a word: ")
print("'a' in word:", "a" in word)
print("'z' not in word:", "z" not in word)

val = None
print("val is None:", val is None)
