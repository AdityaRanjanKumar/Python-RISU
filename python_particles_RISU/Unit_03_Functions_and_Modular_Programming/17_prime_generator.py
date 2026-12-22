def primes_upto(n):
    for num in range(2, n + 1):
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                break
        else:
            yield num

gen = primes_upto(30)
print("First two:", next(gen), next(gen))
print("Rest:", end=" ")
for p in gen:
    print(p, end=" ")
print()
