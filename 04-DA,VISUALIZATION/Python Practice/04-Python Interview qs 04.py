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

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: A lucky number is an element that is the minimum in its row and the maximum in its column.
# Return all lucky numbers.
#
# Input:
matrix = [
    [3, 7, 8],
    [9, 11, 13],
    [15, 16, 17]
]
matrix2 = [
    [13, 27, 18, 11],
    [9, 11, 13, 8],
    [14, 16, 17, 10]
]
#
# Output: [15]
# --------------------------------------------------------------------------------------------
# If i store all row and column minimum and maximum then just compare
def find_lucky(matrix):
    row_len = len(matrix)
    col_len = len(matrix[0])

    row_min = {}
    col_max = {}

    output = []

    for i in range(row_len):
        row_min[i] = min(matrix[i])         # Storing Row minimum
        for j in range(col_len):
            if j in col_max:
                col_max[j] = max(col_max[j], matrix[i][j])
            else:
                col_max[j] = matrix[i][j]

    for i in range(row_len):
        for j in range(col_len):
            ele = matrix[i][j]
            if ele == row_min[i] and ele == col_max[j]:
                output.append(ele)
    return output

print(find_lucky(matrix))
print(find_lucky(matrix2))

# We are iterating through each Row...finding minimum in that row...
# then again iterating thorugh row to check is that value maximum or not
def find_lucky(matrix):
    result = []
    for i in range(len(matrix)):
        minimum = min(matrix[i])            # Row Minimum value
        col = matrix[i].index(minimum)      # Find the index of the minimum in that row
        is_maximum = True                   # Maximum in that column
        for j in range(len(matrix)):
            if matrix[j][col] > minimum:
                is_maximum = False
                break
        if is_maximum:
            result.append(minimum)
    return result
print(find_lucky(matrix))
print(find_lucky(matrix2))

# .index() requires a value to search for.
# Returns the index of the first occurrence.
# Raises ValueError if the value is not found.

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a 2D matrix,
# find the maximum sum of an hourglass-shaped group of seven elements.
#
# An hourglass looks like:
# a b c
#   d
# e f g
#
# Input:
matrix = [
    [1, 2, 3, 0, 0],
    [0, 1, 0, 0, 0],
    [2, 1, 4, 0, 0],
    [0, 0, 0, 0, 0],
    [1, 2, 3, 0, 0]
]
#
# Output: 14
# --------------------------------------------------------------------------------------------
# For each and every element we have to create this hourglass-shaped elements first
# For index = [0,0]; 0: 0-1-2,1: 1, 2: 0-1-2
# For Index = [i,j]; i row: j,j+1,j+2 ; i+1 row: j+1 ; i+2 row: j,j+1,j+2
# Condition follow : i+2 < len(matrix){no of rows}; j+2 < len(matrix[0]){no of columns}
def find_hourglass_shape(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    if not matrix or rows<3 and cols<3:             # No Hourglass possible
        return None

    total = float('-inf')
    for i in range(rows-2):
        for j in range(cols-2):
            hourglass_sum = (
                matrix[i][j] + matrix[i][j+1] + matrix[i][j+2]
                + matrix[i+1][j+1]
                + matrix[i+2][j] + matrix[i+2][j+1] + matrix[i+2][j+2]
            )
            # print(hourglass_sum)
            total = max(total, hourglass_sum)
    return total
print(find_hourglass_shape(matrix))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Just mental thing to identify)
# Problem: Given an array of integers,
# one move consists of increasing n - 1 elements by 1.
# Find the minimum number of moves required to make all elements equal.
#
# Input:
# nums = [1, 2, 3]
#
# Output:
# --------------------------------------------------------------------------------------------
# One move = One move consists of increasing n - 1 elements by 1.
# Increasing n-1 element by 1 ~ decrease 1 element by 1 ==> Main trick
def make_equal(nums):
    lowest = min(nums)
    moves = 0
    for num in nums:
            moves += num-lowest
    return moves
print(make_equal([1,2,3]))
print(make_equal([1,1,1]))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array,
# count the number of contiguous subarrays
# whose sum is equal to the total sum of the array.
#
# Input:
# nums = [3, -3, 3]
#
# Output:
# 3  # Valid subarrays: [3], [3, -3, 3], [3] (total sum = 3)
# --------------------------------------------------------------------------------------------
# Method 1 :
def same_sum(nums):
    total = sum(nums)
    count = 0
    for i in range(len(nums)):
        current_sum = 0
        for j in range(i,len(nums)):
            current_sum += nums[j]
            if current_sum == total:
                count += 1
                # break                     # Why omiting the break..b/c may be longer subarray also give same sum
    return count
print(same_sum([10, 4, -8, 7]))

# ---------------------------------------------
# * Method 2 : Prefix Sum + Hash Map


print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array,
# count the number of positions where splitting the array
# into two non-empty parts gives both parts the same sum.
#
# Input:
# nums = [10, 4, -8, 7]
#
# Output:
# --------------------------------------------------------------------------------------------
def split_sum(nums):
    total = sum(nums)
    left_sum = 0
    count = 0
    for i in range(len(nums)-1):
        left_sum += nums[i]
        right_sum = total - left_sum
        if left_sum == right_sum:
            count += 1
    return count
print(split_sum([10, 4, -8, 7]))
print(split_sum([1, 8, 3, 6]))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Understood sequence vs subarray)
# Problem: A harmonious subsequence is a subsequence in which
# the difference between its maximum and minimum values is exactly 1.
# Find the length of the longest harmonious subsequence.
#
# Input:
# nums = [1, 3, 2, 2, 5, 2, 3, 7]
#
# Output: [3,2,2,2,3]   --> length = 5
# --------------------------------------------------------------------------------------------
# * NOTE:
# Subarray : Should be contiguous
# Subsequence : Relative order has to maintain but not to be contiguous

# ❌ Wrong Method : I get longest subarray...not subsequence
def longest_sequence(nums):
    length = 0
    for i in range(len(nums)):
        current_max = nums[i]
        current_min = nums[i]
        for j in range(i+1,len(nums)):
            current_max = max(current_max, nums[j])
            current_min = min(current_min, nums[j])
            if current_max - current_min == 1:
                length = max(length, j-i+1)
    return length
print(longest_sequence([1, 3, 2, 2, 5, 2, 3, 7]), "Wrong")

# -------------------------------------------------------
# ✅ Correct Method : 
# Hint :
# Count frequencies using Counter.
# Check whether num + 1 exists.
# Keep track of the maximum combined frequency.

from collections import Counter
def find_sequence(nums):
    freq = Counter(nums)
    result = 0
    for num in freq:
        if num+1 in freq:
            length = freq[num] + freq[num+1]
            result = max(result,length)
    return result
print(find_sequence([1, 3, 2, 2, 5, 2, 3, 7]))

# By this method we can't tell the actual subsequence but can tell the number..

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array, replace every element with the greatest element among the elements to its right.
# Replace the last element with -1.
#
# Input:  [17, 18, 5, 4, 6, 1]
# Output:
# --------------------------------------------------------------------------------------------
# reverse the array store the max and convert
def right_max(nums):
    nums.reverse()
    maximum = nums[0]
    nums[0] = -1
    for i in range(1,len(nums)):
        temp = nums[i]
        nums[i] = maximum                   # convert the num to maximum
        maximum = max(maximum, temp)
    nums.reverse()
    return nums
print(right_max([17, 18, 5, 4, 6, 1]))

# ------------------------------------------------------
# Method 2 :
# Looping from reverse rather than reversing the original array
def right_max(nums):
    maximum = -1
    for i in range(len(nums)-1,-1,-1):
        current = nums[i]
        nums[i] = maximum                   # convert the num to maximum
        maximum = max(maximum, current)
    return nums
print(right_max([17, 18, 5, 4, 6, 1]))

