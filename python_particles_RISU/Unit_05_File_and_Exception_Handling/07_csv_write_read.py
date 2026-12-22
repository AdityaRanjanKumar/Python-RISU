import csv
import os

with open("marks.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "marks"])
    w.writerows([["Ravi", 85], ["Priya", 92], ["Aman", 78]])

with open("marks.csv", "r") as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        print(row[0], int(row[1]) + 5)

os.remove("marks.csv")
