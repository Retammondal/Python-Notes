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

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Method 1 done by me...Method 2 is unique...k%n i failed to implement)
# Problem: Given an integer array, rotate it to the right by k positions.
#
# Input:
# nums = [1, 2, 3, 4, 5, 6, 7]
# k = 3
#
# Output: [5, 6, 7, 1, 2, 3, 4]
# --------------------------------------------------------------------------------------------
# * Idea : 
# Rotate by Left --> left se k position aagee
# Rotate by right --> left se (len(arr)-k) position aagee

# Method 1 :
# Circular Array Problems --> We will double the array and count from k
def rotate_array(nums,k):
    n = len(nums)
    if n == 0:
        return
    k = k % n

    circular_arr = nums+nums
    start = n-k
    # return circular_arr[k:len(nums)+k]            # rotate by left
    return circular_arr[start:len(nums)+start]      # rotate by right
print(rotate_array([1, 2, 3, 4, 5, 6, 7], 3))
print(rotate_array([1, 2, 3, 4, 5, 6, 7], 2))

# ---------------------------------------------------------
# * Method 2 : 
# Reverse all elements First : [7, 6, 5, 4, 3, 2, 1]
# Reverse from first to k : [5,6,7]...
# Reverse the rest also : [5,6,7,1,2,3,4]
def rotate(nums,k):
    n = len(nums)
    if n == 0:
        return
    k = k % n                       # Why is that?
                                    # if k >= len(nums); it start again from 1 to k
    def reverse(left,right):
        while left < right:
            nums[left], nums[right] = nums[right],nums[left]
            left += 1
            right -= 1
    reverse(0,n-1)
    reverse(0,k-1)
    reverse(k,n-1)
    return nums
print(rotate([1, 2, 3, 4, 5, 6, 7], 3))

# ===================================================
# METHOD 1: Circular Array Using Concatenation
# Logic: Duplicate the original array by concatenating it with itself.
# Start at index n-k and extract n elements to get the right rotation.
# Time: O(n) | Space: O(n)

# METHOD 2: Three Reversals (In-Place)
# Logic: First reverse the entire array.
# Then reverse the first k elements and the remaining n-k elements.
# This places the last k elements at the beginning while preserving order.
# Time: O(n) | Space: O(1)
            
print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array, sort it based on the frequency of elements.
#
# Rules:
# 1. Elements with lower frequency should appear first.
# 2. If two elements have the same frequency, the larger element should appear first.
#
# Input:  [1, 1, 2, 2, 2, 3]
# Output: [3, 1, 1, 2, 2, 2]
# --------------------------------------------------------------------------------------------
from collections import Counter
# Sort on basis of Frequence
def sort_basis_of_frequence(nums):
    freq = Counter(nums)
    sorted_nums = sorted(nums, key=lambda x:(freq[x],-x))
    return sorted_nums
print(sort_basis_of_frequence([1, 1, 2, 2, 2, 3]))
print(sort_basis_of_frequence([1, 1, 2, 2, 2, 3, 3, 3]))

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an array of integers where each integer is between 1 and n,
# find all elements that appear exactly twice.
#
# You must solve this using an additional space complexity of O(1), excluding the output.
#
# Input:  [4, 3, 2, 7, 8, 2, 3, 1]
# Output: [2,3]
# --------------------------------------------------------------------------------------------
# * Good Understanding :
# where each integer is between 1 and n == 
# It means every number in the array must be between 1 and n (inclusive); n is length of array


# Numbers b/w 1 and n it means we can go with index number
def find_double_exist(nums):
    output = []
    for num in nums:
        idx = abs(num)-1                 # Index position in nums array
        if nums[idx] < 0:
            output.append(abs(num))
        else:
            nums[idx] = -nums[idx]
    return output
print(find_double_exist([4, 3, 2, 7, 8, 2, 3, 1]))


print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two arrays sorted in increasing order,
# find the smallest value that appears in both arrays.
# Return -1 if there is no common value.
#
# Input:
# nums1 = [1, 2, 3, 6]
# nums2 = [2, 3, 4, 5]
#
# Output:
# --------------------------------------------------------------------------------------------
def compare_first_small(arr1,arr2):
    i = 0
    j = 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] == arr2[j]:
            return arr1[i]
        elif arr1[i] > arr2[j]:
            j += 1
        elif arr1[i] < arr2[j]:
            i += 1
    return -1
print(compare_first_small([1, 2, 3, 6], [2, 3, 4, 5]))

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (method 2 is good)
# Problem: Given a list of words and two different target words,
# find the minimum distance between their positions.
#
# Input:
words = [
    "practice", "makes", "perfect",
    "coding", "makes"
]
#
# word1 = "coding"
# word2 = "practice"
#
# Output: 3
# --------------------------------------------------------------------------------------------
def minimum_distance(words,word1,word2):
    if word1 not in words or word2 not in words:
        return 
    word1_occ = [i for i,num in enumerate(words) if num==word1]
    word2_occ = [i for i,num in enumerate(words) if num==word2]
    # print(word1_occ)
    # print(word2_occ)
    i = 0
    j = 0
    min_distance = float('inf')
    while i<len(word1_occ) and j<len(word2_occ):
        first = word1_occ[i]
        second = word2_occ[j]
        min_distance = min(min_distance, abs(first-second))
        # print(min_distance)
        if first<second:
            i += 1
        else:
            j += 1
    return min_distance
print(minimum_distance(words, "makes", "coding"))
print(minimum_distance(words, "practice", "coding"))

# -----------------------------------------------------
# * Method 2 :
# Keep track of last seen indices and calculate distance....For minimum it will be okay
def minimum_distance(words,word1,word2):
    pos1 = -1
    pos2 = -1
    minimum = float('inf')
    for i in range(len(words)):
        if words[i] == word1:
            pos1 = i
        if words[i] == word2:
            pos2 = i
        if pos1 != -1 and pos2 != -1:
            distance = abs(pos1-pos2)
            minimum = min(minimum, distance)
    return minimum
print(minimum_distance(words, "makes", "coding"))
print(minimum_distance(words, "practice", "coding"))       
# ========================================================
# METHOD 1: Store Occurrence Indices + Two Pointers
# Logic: Store all occurrence indices of both target words separately.
# Use two pointers to compare their positions and calculate the minimum
# absolute distance.
# Move the pointer pointing to the smaller index because a closer
# pair can only be found by advancing it.

# METHOD 2: Single Traversal + Last Seen Indices
# Logic: Track the latest positions of both target words.
# Whenever either word is encountered, update its position.
# If both positions are available, calculate their distance
# and update the minimum.

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Very simple but interpreted wrong..😅)
# Problem: Given two strings a and b, find the length of the longest uncommon subsequence.
# An uncommon subsequence is a subsequence of one string that is not a subsequence of the other.
#
# Input:
# a = "aba"
# b = "cdc"
#
# Output: 3
# --------------------------------------------------------------------------------------------
# For longest possible subsequence we have to take from first to end and one after one we can remove
# Problem is removing one from first may not be the ans but removing from last can be..
# ❌ Wrong Approach
# Very Simple : if they are not equal longest one will be ans
def find_length(a,b):
    if a == b:
        return -1
    return max(len(a),len(b))
print(find_length('aba','cdc'))
print(find_length('aaa','aaa'))

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two strings s and t, determine whether s is a subsequence of t.
# A subsequence preserves character order, but characters do not need to be consecutive.
#
# Input:
s = "abc"
t = "ahbgdc"
#
# Output: True
# --------------------------------------------------------------------------------------------
# Method 1:
def subsequence(s,t):
    i = 0
    for ch in s:
        while i<len(t) and t[i] != ch:
                i += 1
        if i >= len(t):
            return False
        i += 1                  # Move already matched character in t
    return True
print(subsequence(s,t))

# Method 2 :
# Loop through both using while and when match go forward for both..if not match only go for t
def subsequence(s,t):
    i = 0
    j = 0
    while i<len(s) and j<len(t):
        if s[i] == t[j]:
            i += 1
        j += 1
    return i == len(s)
print(subsequence(s,t))