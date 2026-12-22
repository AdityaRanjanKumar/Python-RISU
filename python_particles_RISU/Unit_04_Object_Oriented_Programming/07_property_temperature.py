class Temperature:
    def __init__(self, c):
        self.__c = c

    @property
    def celsius(self):
        return self.__c

    @celsius.setter
    def celsius(self, val):
        if val < -273.15:
            print("Too low")
        else:
            self.__c = val

    @property
    def fahrenheit(self):
        return (self.__c * 9 / 5) + 32

t = Temperature(25)
print(t.celsius, "C =", t.fahrenheit, "F")
t.celsius = -300
t.celsius = 100
print(t.celsius, "C =", t.fahrenheit, "F")
