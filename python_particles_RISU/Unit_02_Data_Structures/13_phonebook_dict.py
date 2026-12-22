contacts = {"Ravi": "9876543210", "Priya": "9123456780", "Aman": "9988776655"}

contacts["Neha"] = "9012345678"
contacts["Ravi"] = "9876500000"

name = input("Search name: ").strip().title()
print("Phone:", contacts.get(name, "Not found"))

contacts.pop("Aman")
for k, v in contacts.items():
    print(k, ":", v)
