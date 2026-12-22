total_sec = int(input("Enter seconds: "))

hrs = total_sec // 3600
rem = total_sec % 3600
mins = rem // 60
sec = rem % 60

print(f"{hrs}h {mins}m {sec}s")
