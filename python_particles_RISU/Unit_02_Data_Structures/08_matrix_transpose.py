mat = [
    [1, 2, 3],
    [4, 5, 6]
]

rows = len(mat)
cols = len(mat[0])
trans = []

for c in range(cols):
    row = []
    for r in range(rows):
        row.append(mat[r][c])
    trans.append(row)

for row in trans:
    for val in row:
        print(val, end=" ")
    print()
