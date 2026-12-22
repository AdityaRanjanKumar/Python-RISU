import os
import shutil

fname = "report.txt"
if os.path.exists(fname):
    os.remove(fname)

try:
    with open(fname, "x") as f:
        f.write("Version 1\n")
    with open(fname, "x") as f:
        f.write("Version 2\n")
except FileExistsError:
    print("File already exists, not overwritten")

shutil.copy(fname, fname + ".bak")

temp = fname + ".tmp"
try:
    with open(temp, "w") as f:
        f.write("Version 2 safe\n")
    os.replace(temp, fname)
except OSError as e:
    print("Write failed:", e)
    if os.path.exists(temp):
        os.remove(temp)

with open(fname, "r") as f:
    print("Current:", f.read().strip())
with open(fname + ".bak", "r") as f:
    print("Backup:", f.read().strip())

os.remove(fname)
os.remove(fname + ".bak")
