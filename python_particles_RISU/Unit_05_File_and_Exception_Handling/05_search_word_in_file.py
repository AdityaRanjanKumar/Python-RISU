import os

with open("names.txt", "w") as f:
    f.writelines(["Ravi\n", "Priya\n", "Aman\n", "Neha\n"])

word = "Aman"
found = False

with open("names.txt", "r") as f:
    for num, line in enumerate(f, start=1):
        if word in line:
            print(f"Found on line {num}: {line.strip()}")
            found = True

if not found:
    print("Not found")

os.remove("names.txt")
