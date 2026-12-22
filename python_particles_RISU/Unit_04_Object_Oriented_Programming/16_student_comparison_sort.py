class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __eq__(self, other):
        return self.marks == other.marks

    def __lt__(self, other):
        return self.marks < other.marks

    def __str__(self):
        return f"{self.name}: {self.marks}"

students = [Student("Ravi", 85), Student("Priya", 92), Student("Aman", 78)]
students.sort()

for s in students:
    print(s)
