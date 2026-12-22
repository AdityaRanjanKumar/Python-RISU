import os

with open("nums.txt", "w") as f:
    f.write("10\n20\nabc\n30\n")

total = 0
bad = 0

try:
    with open("nums.txt", "r") as f:
        for num, line in enumerate(f, start=1):
            try:
                total += int(line.strip())
            except ValueError:
                print(f"Skipping line {num}: {line.strip()}")
                bad += 1
except FileNotFoundError:
    print("File not found")
else:
    print("Total:", total, "Bad lines:", bad)

os.remove("nums.txt")
