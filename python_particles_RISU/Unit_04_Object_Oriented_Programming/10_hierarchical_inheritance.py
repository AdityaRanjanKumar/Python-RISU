class Vehicle:
    def __init__(self, name):
        self.name = name

    def start(self):
        print(self.name, "started")

class Car(Vehicle):
    def wheels(self):
        print("4 wheels")

class Bike(Vehicle):
    def wheels(self):
        print("2 wheels")

c = Car("Swift")
b = Bike("Pulsar")
c.start()
c.wheels()
b.start()
b.wheels()
