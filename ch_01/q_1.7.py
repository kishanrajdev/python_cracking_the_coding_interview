# rotate matrix
# [1 2 3 4]
# [5 6 7 8]
# [9 10 11 12]
# [13 14 15 16]
import math

def rotate_matrix(matrix):
    n = len(matrix)
    if n == 0 or n != len(matrix[0]):
        return None

    for layer in range(n // 2):
        first = layer
        last = n - layer - 1

        for i in range(first, last):
            offset = i - first

            # save top
            top = matrix[first][i]

            # left → top
            matrix[first][i] = matrix[last - offset][first]

            # bottom → left
            matrix[last - offset][first] = matrix[last][last - offset]

            # right → bottom
            matrix[last][last - offset] = matrix[i][last]

            # top → right
            matrix[i][last] = top

    print(matrix)

rotate_matrix([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])
rotate_matrix([[1,2,3],[4,5,6],[7,8,9]])