class Device:
    def __init__(self, brand):
        self.brand = brand

class Computer(Device):
    def __init__(self, brand, ram):
        super().__init__(brand)
        self.ram = ram

class Laptop(Computer):
    def __init__(self, brand, ram, battery):
        super().__init__(brand, ram)
        self.battery = battery

    def info(self):
        print(f"{self.brand} | {self.ram}GB RAM | {self.battery}h battery")

lap = Laptop("HP", 16, 8)
lap.info()
