def calc(a, op, b):
    try:
        a = float(a)
        b = float(b)
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            return a / b
        else:
            raise ValueError("Invalid operator")
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except ValueError as e:
        return f"Bad input: {e}"

print(calc("10", "/", "2"))
print(calc("10", "/", "0"))
print(calc("abc", "+", "5"))

data = {"a": 1}
try:
    print(data["b"])
except LookupError:
    print("Key not found")
