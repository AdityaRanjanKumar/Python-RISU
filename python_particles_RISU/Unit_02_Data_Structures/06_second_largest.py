nums = [12, 45, 7, 45, 23, 39, 18]
unique = []

for x in nums:
    if x not in unique:
        unique.append(x)

s = sorted(unique)
if len(s) >= 2:
    print("Second largest:", s[-2])
else:
    print("Not enough unique values")
