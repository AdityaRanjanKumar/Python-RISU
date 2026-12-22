p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time (years): "))

si = (p * r * t) / 100
total = p + si

print("Principal", p, sep=": ")
print("Simple Interest: {:.2f}".format(si))
print(f"Total Amount: {total:.2f}", end=" Rs\n")
