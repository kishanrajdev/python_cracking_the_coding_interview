# zero matrix - if an element in M * N matrix is 0, set entire row and column to zero
import traceback


def zero_matrix(matrix):
    # try:
    if not matrix or not matrix[0]:
        return matrix

    m = len(matrix)
    n = len(matrix[0])

    zero_rows = set([row for row in range(m) for col in range(n) if matrix[row][col] == 0 ])
    zero_cols = set([col for row in range(m) for col in range(n) if matrix[row][col] == 0 ])
    # for row in range(m):
    #     for col in range(n):
    #         if matrix[row][col] == 0:
    #             zero_rows.add(row)
    #             zero_cols.add(col)

    for row in zero_rows:
        for col in range(n):
            matrix[row][col] = 0

    for col in zero_cols:
        for row in range(m):
            matrix[row][col] = 0
    return matrix
    # except Exception as e:
    #     traceback.print_exc()
    #     return None


print(zero_matrix([]))
print(zero_matrix([[1,2,3], [0,5,6],[7,8,9]]))