print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a square matrix,
# calculate the sum of its primary and secondary diagonals.
# If the matrix has an odd number of rows, do not count the center element twice.
#
# Input:
matrix = [
    [1, 2, 4],
    [4, 5, 6],
    [9, 8, 9]
]
matrix2 = [
    [1, 2, 4, 6],
    [4, 5, 6, 9],
    [9, 8, 9, 2],
    [2, 3, 7, 1]
]
#
# Output:
# --------------------------------------------------------------------------------------------
# Square Matrix : Rows and Columns no. are same
# Primary Diagonal Sum --> 0-0,1-1,2-2
# Secondary Diagonal Sum --> 0-2,1-1,2-0

# Odd Number of rows --> primary = 1+5+9; secondary = 9+4(no inclusion of 5)
def diagonal_sum(matrix):
    n = len(matrix)
    primary_total = 0
    secod_total = 0
    i = 0
    while i<n:
        primary_total += matrix[i][i]                   # Primary Sum
        if i != n-i-1:
            secod_total += matrix[i][n-i-1]
        i += 1
    return [primary_total, secod_total]
print(diagonal_sum(matrix))
print(diagonal_sum(matrix2))

