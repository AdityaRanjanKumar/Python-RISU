class Student:
    def set_data(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(self.name, self.age)

s1 = Student()
s1.set_data("Ravi", 20)
s1.show()

print(isinstance(s1, Student))
print(hasattr(s1, "name"))
print(getattr(s1, "age"))
