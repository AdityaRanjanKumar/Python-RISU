import csv
import os

rows = [
    {"name": "Ravi", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Aman", "marks": 78}
]

with open("students.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["name", "marks"])
    w.writeheader()
    w.writerows(rows)

total = 0
count = 0
top_name = ""
top_marks = -1

with open("students.csv", "r") as f:
    for row in csv.DictReader(f):
        m = int(row["marks"])
        total += m
        count += 1
        if m > top_marks:
            top_marks = m
            top_name = row["name"]

print("Average:", total / count)
print("Topper:", top_name, top_marks)
os.remove("students.csv")
