fruits = ["apple", "banana", "cherry"]

fruits.append("mango")
fruits.insert(1, "kiwi")
fruits.extend(["grape", "banana"])
print("After adding:", fruits)

print("Count of banana:", fruits.count("banana"))
print("Index of cherry:", fruits.index("cherry"))

fruits.remove("banana")
last = fruits.pop()
print("Popped:", last)

backup = fruits.copy()
fruits.sort()
print("Sorted:", fruits)
fruits.reverse()
print("Reversed:", fruits)
print("Backup:", backup)
