class InvalidMarksError(Exception):
    pass

def check_marks(m):
    if m < 0 or m > 100:
        raise InvalidMarksError("Marks must be between 0 and 100")
    return m

for val in [85, 120]:
    try:
        print("Valid:", check_marks(val))
    except InvalidMarksError as e:
        print("Error:", e)
