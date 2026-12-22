import os

with open("data.txt", "w+") as f:
    f.write("Ravi\nPriya\nAman\n")
    print("Pos after write:", f.tell())
    f.seek(0)
    print("First line:", f.readline().strip())
    print("Pos now:", f.tell())
    f.seek(0)
    print("All lines:", f.readlines())

os.remove("data.txt")
