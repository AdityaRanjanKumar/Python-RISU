def get_average(scores: list) -> float:
    total: float = 0
    for s in scores:
        total += s
    return total / len(scores)

def get_grade(avg: float) -> str:
    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 50:
        return "C"
    return "D"

marks: list = [82, 91, 76, 88]
avg: float = get_average(marks)
print(f"Avg: {avg:.2f}, Grade: {get_grade(avg)}")
