import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()
        print(f"Time taken: {end - start:.5f} sec")
        return res
    return wrapper

@timer
def sum_upto(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print("Sum:", sum_upto(100000))
