p1 = (2, 3)
p2 = (6, 6)
single = (5,)

x1, y1 = p1
x2, y2 = p2

dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print("Distance:", dist)
print("Single tuple type:", type(single))
print("2 in p1:", 2 in p1)
