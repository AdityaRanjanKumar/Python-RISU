import os

with open("log.txt", "w") as f:
    f.write("Line 1\n")

with open("log.txt", "a") as f:
    f.write("Line 2\n")
    f.write("Line 3\n")

with open("log.txt", "r") as f:
    print(f.read(), end="")

os.remove("log.txt")
