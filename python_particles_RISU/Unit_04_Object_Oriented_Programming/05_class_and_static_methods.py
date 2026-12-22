class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):
        name, age = text.split("-")
        return cls(name, int(age))

    @staticmethod
    def is_adult(age):
        return age >= 18

s = Student.from_string("Aman-20")
print(s.name, s.age)
print("Adult?", Student.is_adult(s.age))
