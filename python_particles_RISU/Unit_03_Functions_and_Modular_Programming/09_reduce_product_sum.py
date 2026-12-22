from functools import reduce

def make_multiplier(k):
    def mult(x):
        return x * k
    return mult

nums = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, nums)
prod = reduce(lambda a, b: a * b, nums)

print("Sum:", total)
print("Product:", prod)

times3 = make_multiplier(3)
print("7 x 3 =", times3(7))
