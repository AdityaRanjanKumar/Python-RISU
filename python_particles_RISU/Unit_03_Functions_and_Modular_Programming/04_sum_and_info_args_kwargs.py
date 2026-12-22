def add_all(*nums):
    total = 0
    for x in nums:
        total += x
    return total

def show_student(name, **details):
    print("Name:", name)
    for k, v in details.items():
        print(k, ":", v)

print("Sum:", add_all(5, 10, 15, 20))
show_student("Ravi", age=20, branch="CSE", sem=2)
