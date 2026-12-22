def divide(a, b):
    try:
        ans = a / b
    except ZeroDivisionError as e:
        print("Error:", e)
        return None
    else:
        print("Success")
        return ans
    finally:
        print("Done")

print(divide(10, 2))
print(divide(10, 0))
