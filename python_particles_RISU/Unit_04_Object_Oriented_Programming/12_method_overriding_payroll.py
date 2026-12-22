class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def show(self):
        super().show()
        print("Total with bonus:", self.salary + self.bonus)

e = Employee("Aman", 30000)
m = Manager("Ravi", 60000, 10000)
e.show()
m.show()
