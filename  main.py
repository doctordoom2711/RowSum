def sum_of_rows(matrix):
    row_sums = []
    for row in matrix:
        total = 0
        for element in row:
            total += element
        row_sums.append(total)
    return row_sums


matrix_example = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = sum_of_rows(matrix_example)

for i in range(len(result)):
    print(f"Row {i + 1}: {result[i]}")
