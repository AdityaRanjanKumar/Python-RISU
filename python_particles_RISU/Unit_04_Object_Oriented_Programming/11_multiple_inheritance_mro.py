class A:
    def show(self):
        print("From A")

class B(A):
    def show(self):
        print("From B")

class C(A):
    def show(self):
        print("From C")

class D(B, C):
    pass

obj = D()
obj.show()
print(D.mro())
