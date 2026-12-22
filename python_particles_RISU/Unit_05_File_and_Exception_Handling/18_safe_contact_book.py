import csv
import os

FILE = "contacts.csv"
FIELDS = ["name", "phone"]

class DuplicateContactError(Exception):
    pass

def load_contacts():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r", newline="") as f:
        return list(csv.DictReader(f))

def add_contact(name, phone):
    contacts = load_contacts()
    for c in contacts:
        if c["name"].lower() == name.lower():
            raise DuplicateContactError(f"{name} already exists")
    contacts.append({"name": name, "phone": phone})
    temp = FILE + ".tmp"
    with open(temp, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(contacts)
    os.replace(temp, FILE)
    print("Saved:", name)

if os.path.exists(FILE):
    os.remove(FILE)

for n, p in [("Ravi", "9876543210"), ("Priya", "9123456780"), ("ravi", "9000000000")]:
    try:
        add_contact(n, p)
    except DuplicateContactError as e:
        print("Error:", e)

print(load_contacts())
os.remove(FILE)
