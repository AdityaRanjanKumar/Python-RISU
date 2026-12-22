sentence = input("Enter sentence: ").lower()
words = sentence.split()
freq = {}

for w in words:
    w = w.strip(".,!?")
    if w != "":
        freq[w] = freq.get(w, 0) + 1

for k, v in freq.items():
    print(k, ":", v)
