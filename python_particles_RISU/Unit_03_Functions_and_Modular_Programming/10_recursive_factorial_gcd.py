def fact(n):
    if n <= 1:
        return 1
    return n * fact(n - 1)

def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print("5! =", fact(5))
print("GCD(48, 18) =", gcd(48, 18))
