import os

f = open("note.txt", "w")
f.write("Hello Python file handling\n")
f.close()

with open("note.txt", "r") as f:
    print(f.read().strip())

print("Exists:", os.path.exists("note.txt"))
print("Size:", os.path.getsize("note.txt"))
os.remove("note.txt")
