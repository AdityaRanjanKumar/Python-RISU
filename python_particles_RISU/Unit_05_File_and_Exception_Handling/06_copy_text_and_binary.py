import os

with open("src.txt", "w") as f:
    f.write("Backup text line 1\nBackup text line 2\n")

with open("src.txt", "r") as src, open("dst.txt", "w") as dst:
    for line in src:
        dst.write(line)

with open("raw.bin", "wb") as f:
    f.write(bytes([10, 20, 30, 40]))

with open("raw.bin", "rb") as src, open("raw_copy.bin", "wb") as dst:
    dst.write(src.read())

print("Text copy size:", os.path.getsize("dst.txt"))
print("Binary copy size:", os.path.getsize("raw_copy.bin"))

for name in ["src.txt", "dst.txt", "raw.bin", "raw_copy.bin"]:
    os.remove(name)
