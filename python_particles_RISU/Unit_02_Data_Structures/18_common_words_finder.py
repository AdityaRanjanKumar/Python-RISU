s1 = input("First sentence: ").lower().split()
s2 = input("Second sentence: ").lower().split()

set1 = set(s1)
set2 = set(s2)

print("Common words:", set1 & set2)
print("Only in first:", set1 - set2)
print("Only in second:", set2 - set1)
print("All unique words:", set1 | set2)
