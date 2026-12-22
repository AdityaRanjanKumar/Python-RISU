import sys

memo = {}

def fib(n):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

print("Recursion limit:", sys.getrecursionlimit())
for i in range(10):
    print(fib(i), end=" ")
print()
print("fib(30):", fib(30))
