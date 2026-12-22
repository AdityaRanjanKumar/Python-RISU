def rect_stats(l, w):
    area = l * w
    peri = 2 * (l + w)
    return area, peri

def is_even(n):
    return n % 2 == 0

a, p = rect_stats(6, 4)
print("Area:", a, "Perimeter:", p)
print("Is 10 even?", is_even(10))
print("Is 7 even?", is_even(7))
