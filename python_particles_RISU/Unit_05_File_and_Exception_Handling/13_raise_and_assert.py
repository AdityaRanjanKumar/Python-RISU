def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    set_age(-5)
except ValueError as e:
    print("Caught:", e)

marks = 85
assert marks >= 0 and marks <= 100, "Invalid marks"
print("Marks ok:", marks)
