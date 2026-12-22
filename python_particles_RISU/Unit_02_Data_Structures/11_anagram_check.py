s1 = input("First word: ").strip().lower().replace(" ", "")
s2 = input("Second word: ").strip().lower().replace(" ", "")

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not anagram")
