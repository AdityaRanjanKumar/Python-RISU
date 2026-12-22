class Rectangle:
    def __init__(self, l=1, w=1):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w

    def perimeter(self):
        return 2 * (self.l + self.w)

r1 = Rectangle()
r2 = Rectangle(5, 3)
print("r1 area:", r1.area())
print("r2 area:", r2.area(), "peri:", r2.perimeter())
