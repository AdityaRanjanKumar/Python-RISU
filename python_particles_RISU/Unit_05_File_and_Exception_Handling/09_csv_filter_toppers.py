import csv
import os

with open("all.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "marks"])
    w.writerows([["Ravi", 85], ["Priya", 92], ["Aman", 72], ["Neha", 88]])

with open("all.csv", "r") as src, open("toppers.csv", "w", newline="") as dst:
    r = csv.DictReader(src)
    w = csv.DictWriter(dst, fieldnames=r.fieldnames)
    w.writeheader()
    for row in r:
        if int(row["marks"]) >= 80:
            w.writerow(row)

with open("toppers.csv", "r") as f:
    for row in csv.DictReader(f):
        print(row["name"], row["marks"])

os.remove("all.csv")
os.remove("toppers.csv")
