nums = [1, 2, 2, 3, 4, 4, 5, 1]
s = set(nums)
s.add(6)
s.discard(99)
s.remove(2)

print("Unique set:", s)
print("Back to list:", sorted(list(s)))
