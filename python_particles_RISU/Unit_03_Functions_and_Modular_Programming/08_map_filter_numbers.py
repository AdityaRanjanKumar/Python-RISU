nums = [1, 2, 3, 4, 5, 6, 7, 8]

evens = list(filter(lambda x: x % 2 == 0, nums))
squares = list(map(lambda x: x * x, evens))

print("Evens:", evens)
print("Squares of evens:", squares)
