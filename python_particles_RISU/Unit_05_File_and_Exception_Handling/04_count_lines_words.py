import os

with open("sample.txt", "w") as f:
    f.write("Python is simple\n")
    f.write("Files store data on disk\n")

lines = 0
words = 0
chars = 0

with open("sample.txt", "r") as f:
    for line in f:
        lines += 1
        words += len(line.split())
        chars += len(line)

print("Lines:", lines)
print("Words:", words)
print("Chars:", chars)
os.remove("sample.txt")
