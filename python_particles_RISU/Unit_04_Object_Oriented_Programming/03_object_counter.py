class Student:
    college = "Rungta"
    count = 0

    def __init__(self, name):
        self.name = name
        self.marks = []
        Student.count += 1

s1 = Student("Ravi")
s2 = Student("Priya")
s1.marks.append(85)

print("Total students:", Student.count)
print("College:", s1.college)
print("s1 dict:", s1.__dict__)
print("s2 marks:", s2.marks)
