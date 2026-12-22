total_calls = 0

def track_call():
    global total_calls
    total_calls += 1

def make_counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

track_call()
track_call()
print("Global calls:", total_calls)

c = make_counter()
print(c(), c(), c())
