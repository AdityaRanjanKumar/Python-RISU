square = lambda x: x * x
print("Square of 6:", square(6))

students = [("Ravi", 85), ("Priya", 92), ("Aman", 78), ("Neha", 88)]
by_marks = sorted(students, key=lambda s: s[1], reverse=True)
print(by_marks)
