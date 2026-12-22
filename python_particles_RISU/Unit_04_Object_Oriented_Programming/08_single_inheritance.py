class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def show(self):
        print(self.name, self.age, self.course)

s = Student("Priya", 20, "Python")
s.show()
print(issubclass(Student, Person))
print(isinstance(s, Person))
