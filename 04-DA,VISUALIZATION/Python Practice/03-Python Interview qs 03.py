print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a matrix with r rows and c columns,
# reshape it into a matrix with the requested number of rows and columns.
# The original order of elements must be maintained.
# If reshaping is not possible, return the original matrix.
#
# Input:
matrix = [
    [1, 2],
    [3, 4]
]
#
# r = 1
# c = 4
#
# Output:
# --------------------------------------------------------------------------------------------
# Method 1 :
# First change the matrix to normal single array then do whatever
def change_matrix(matrix,row,col):
    curr_row = len(matrix)
    curr_col = len(matrix[0])
    if row * col != curr_col * curr_row:
        return matrix

    def convert_singular(input_matrix):
        singular_matrix = []
        for mat in input_matrix:
            for elem in mat:
                singular_matrix.append(elem)
        return singular_matrix

    singular_matrix = convert_singular(matrix)
    singular_matrix.reverse()

    new_matrix = []
    # print(singular_matrix)

    for r in range(row):
        new_arr = []
        for c in range(col):
            new_arr.append(singular_matrix.pop())
        new_matrix.append(new_arr)
           
    return new_matrix

print(change_matrix(matrix,1,4))
print(change_matrix(matrix,1,5))
print(change_matrix([[1, 2], [3, 4]], 4, 1))

# -----------------------------------------------------------
# Method 2 :
def change_matrix(matrix,row,col):
    curr_row = len(matrix)
    curr_col = len(matrix[0])
    if row * col != curr_col * curr_row:
        return matrix
    
    result = []
    current_row = []
    for i in range(curr_row):
        for j in range(curr_col):
            current_row.append(matrix[i][j])
            if len(current_row) == col:
                result.append(current_row)
                current_row = []
    return result
print(change_matrix(matrix,1,4))
print(change_matrix(matrix,1,5))
print(change_matrix([[1, 2], [3, 4]], 4, 1))

# ---------------------------------------------------------
# Method 3 : Numpy
import numpy as np
def change_matrix(matrix,row,col):
    curr_row = len(matrix)
    curr_col = len(matrix[0])
    if row * col != curr_col * curr_row:
        return matrix
    
    mat_numpy = np.array(matrix)
    return (mat_numpy.reshape(row,col)).tolist()
print(change_matrix(matrix,1,4))
print(change_matrix(matrix,1,5))
print(change_matrix([[1, 2], [3, 4]], 4, 1))

# ==========================================================
# METHOD 1: Flatten + Reverse + Pop
# Logic: First convert the 2D matrix into a single list.
# Reverse the list and use pop() to fill the new matrix
# row by row while maintaining the original order.

# METHOD 2: Direct Traversal + Row Building
# Logic: Traverse the original matrix row by row.
# Append each element to a temporary row.
# Whenever the temporary row reaches the requested column size,
# append it to the result and create a new empty row.


# METHOD 3: NumPy Reshape
# Logic: Convert the matrix into a NumPy array and use reshape()
# to create the requested dimensions.
# Convert the resulting NumPy array back into a Python list.

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an m × n matrix, if any element is zero,
# set its entire row and column to zero.
# You must modify the original matrix.
#
# Input:
matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]
#
# Output:
# --------------------------------------------------------------------------------------------
# Method 1 :
# Iterate through each item...
# Limitation : only takes the last 0..
def make_zero_matrix(matrix):
    if not matrix or not matrix[0]:
        return matrix
    row = len(matrix)
    col = len(matrix[0])
    position = []
    for i in range(row):
        for j in range(col):
            if matrix[i][j] == 0:
                position = [i,j]
    for i in range(row):
        for j in range(col):
            if j == position[1] or i == position[0]:
                matrix[i][j] = 0
    return matrix

matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]
print(make_zero_matrix(matrix))

# Method 2 :
def make_zero_matrix(matrix):
    if not matrix or not matrix[0]:
        return matrix
    row = len(matrix)
    col = len(matrix[0])
    
    zero_rows = set()
    zero_cols = set()

    for i in range(row):
        for j in range(col):
            if matrix[i][j] == 0:
                zero_rows.add(i)
                zero_cols.add(j)
    for i in range(row):
        for j in range(col):
            if i in zero_rows or j in zero_cols:
                matrix[i][j] = 0
    return matrix
matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]
print(make_zero_matrix(matrix))

# ==============================================================
# METHOD 1: Single Zero Position Tracking
# Logic: Traverse the matrix and store the position of each zero.
# The current implementation overwrites the previous position,
# so it only handles the last zero found.
# Limitation: Incorrect when multiple zeros exist.

# METHOD 2: Using Sets to Track Zero Rows and Columns
# Logic: First traverse the matrix and store all row and column
# indices containing zeros in two separate sets.
# Traverse again and set an element to zero if its row or
# column exists in the corresponding set.

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: You are given a list of non-overlapping intervals sorted by their starting points.
# Insert a new interval into the list and merge any overlapping intervals.
#
# Input:
intervals = [[1, 3], [6, 9]]
newInterval = [2, 5]
#
# Output:
# --------------------------------------------------------------------------------------------
# As all intervals are in sorted on base of starting point
# If newInterval's start is > end of point...just add it..
def define_intervals(intervals,newInterval):
    result = []
    i = 0
    n = len(intervals)
    while i < n and intervals[i][1] < newInterval[0]:       # Intervals before the new interval
        result.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(newInterval[0], intervals[i][0])
        newInterval[1] = max(newInterval[1], intervals[i][1])
        i += 1
    result.append(newInterval)
    while i < n:                                # End cases intervals
        result.append(intervals[i])
        i += 1
    
    return result
print(define_intervals(intervals, newInterval))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a collection of intervals, merge all overlapping intervals and return the non-overlapping intervals.
#
# Input:
# [[1, 3], [2, 6], [8, 10], [15, 18]]
#
# Output:
# [[1, 6], [8, 10], [15, 18]]
# --------------------------------------------------------------------------------------------
def merge_intervals(intervals):
    intervals_sort = sorted(intervals,key=lambda x:x[0])
    result = []
    for interval in intervals:
        if not result or interval[0] > result[-1][1]:
            result.append(interval)
        else:
            result[-1][1] = max(result[-1][1], interval[1])
    return result
print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI(Learnt cmp_to_key)
# Problem: Given a list of non-negative integers,
# arrange them such that they form the largest possible number.
#
# Input:  [3, 30, 34, 5, 9]
# Output:
# --------------------------------------------------------------------------------------------
# For largest number obviously one after one from leftmost should be greatest
# To get the first digit from any integer ==> number // 10
def largest_possible_number(nums):
    nums_str = list(map(str, nums))
    nums_str_sort = sorted(nums_str, key=lambda x:x[0], reverse=True)
    return "".join(nums_str_sort)
print(largest_possible_number([3, 30, 34, 5, 9]))

# ❌ THis Method is Wrong ?
# e.g., 34, 3, 30 --> by my approach --> 34303 but ans is 34330
#       3, 30     --> 303 but ans is 330
# ✅ Right Approach ?
# compare b/w two number a & b ==> a+b > b+a ==> write in order 'ab'
# If I do sorting on basis of Sum of all numbers in a String Integer

from functools import cmp_to_key
def largest_possible_number(nums):
    def compare(a,b):
        if a+b > b+a:
            return -1           # a comes first
        elif a+b < b+a:
            return 1            # b comes first
        return 0
    # This upper function tells Python which element comes first
    # Sorted() doesn't directly accepts this type of Comparison...comes cmp_to_key
    # * What cmp_to_key does...compare each and every pair to sort Python List
    #       - Negative = first argument comes before second.
    #       - Positive = first argument comes after second.
    #       - Zero = equivalent.
    
    nums_str = list(map(str, nums))
    nums_str_sort = sorted(nums_str, key=cmp_to_key(compare))
    result = "".join(nums_str_sort)
    
    return "0" if result[0] == "0" else result      # handle [0,0,0] -> '000' -> '0'