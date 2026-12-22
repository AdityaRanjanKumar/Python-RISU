nums = [4, 7, 2, 4, 9, 7, 1, 2]
unique = []

for x in nums:
    if x not in unique:
        unique.append(x)

print("Original:", nums)
print("Without duplicates:", unique)
