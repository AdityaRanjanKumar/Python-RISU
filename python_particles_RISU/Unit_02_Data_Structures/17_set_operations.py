a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
c = {1, 2}

print("Union:", a | b)
print("Intersection:", a & b)
print("A - B:", a - b)
print("Symmetric diff:", a ^ b)
print("c subset of a:", c.issubset(a))
print("a superset of c:", a.issuperset(c))
