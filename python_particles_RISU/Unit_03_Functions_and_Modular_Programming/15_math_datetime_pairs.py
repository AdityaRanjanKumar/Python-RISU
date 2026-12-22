import math
import datetime
import itertools

r = 5
area = math.pi * math.pow(r, 2)
print("Circle area:", f"{area:.2f}")
print("Today:", datetime.date.today())

players = ["Ravi", "Aman", "Priya", "Neha"]
pairs = list(itertools.combinations(players, 2))
print("Pairs:", pairs)
