students = {
    "Ravi": {"Python": 85, "Math": 78, "DSA": 82},
    "Priya": {"Python": 92, "Math": 90, "DSA": 88},
    "Aman": {"Python": 70, "Math": 75, "DSA": 72}
}

avgs = {}
for name, subs in students.items():
    total = 0
    for m in subs.values():
        total += m
    avg = total / len(subs)
    avgs[name] = avg
    print(f"{name}: {avg:.2f}")

topper = max(avgs, key=avgs.get)
print("Topper:", topper, f"({avgs[topper]:.2f})")
