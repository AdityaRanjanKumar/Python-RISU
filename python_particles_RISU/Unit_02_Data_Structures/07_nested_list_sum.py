mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

total = 0
for i in range(len(mat)):
    row_sum = 0
    for j in range(len(mat[i])):
        row_sum += mat[i][j]
        total += mat[i][j]
    print(f"Row {i + 1} sum:", row_sum)

print("Total sum:", total)
