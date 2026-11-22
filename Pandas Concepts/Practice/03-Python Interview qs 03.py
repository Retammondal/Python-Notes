print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array and two numbers x and y,
# find the minimum difference between their indices.
#
# Input:
# arr = [3, 5, 4, 2, 6, 5, 6, 2]
# x = 3
# y = 6
#
# Output: 4
# --------------------------------------------------------------------------------------------
# Method 1 : 
# Write all the index appearances in formm of array in a object
# Then compare those two array to find minimum
def min_diff(arr, x, y):
    index = {x:[ ], y:[ ]}                                      # Store all indices where x and y appear
    for i in range(len(arr)):
        if arr[i] in index:
            index[arr[i]].append(i)
    
    first_ele = index[x]
    second_ele = index[y]

    if not first_ele or not second_ele:                         # Handle case if both num not exist
        return -1
    
    i = 0                                         # Compare the two sorted index lists using two pointers
    j = 0
    min_diff = float('inf')
    while i<len(first_ele) and j<len(second_ele):
                                                  # Update minimum distance before moving a pointer
        min_diff = min(min_diff, abs(first_ele[i]-second_ele[j]))
        if first_ele[i]<second_ele[j]:
            i += 1
        else:
            j += 1

    return min_diff
print(min_diff([3, 5, 4, 2, 6, 5, 6, 2],3,6))
print(min_diff([6, 1, 2, 6, 3],3,6))
print(min_diff([3, 9, 9, 6, 3, 9, 9, 6],3,6))

# Method 2 : Optimal
# Assigning x,y position as -1; 
# now iterate through arr and if num be x or y put that index and get minimum if last opposite is not -1
def min_diff_optimal(arr,x,y):
    last_x = -1                                 # Storing the latest occurance of x/y
    last_y = -1
    min_distance = float('inf')

    for i,value in enumerate(arr):
        if value == x:
            last_x = i
            if last_y != -1:
                min_distance = min(min_distance, abs(last_x - last_y))
        elif value == y:
            last_y = i
            if last_x != -1:
                min_distance = min(min_distance, abs(last_x - last_y))
    return -1 if min_distance == float('inf') else min_distance

print(min_diff_optimal([3, 5, 4, 2, 6, 5, 6, 2],3,6))
print(min_diff_optimal([6, 1, 2, 6, 3],3,6))
print(min_diff_optimal([3, 9, 9, 6, 3, 9, 9, 6],3,6))
             
# METHOD 1: Using Dictionary + Two Pointers
# Logic: Store all occurrence indices of x and y, then use
# two pointers to find the minimum distance between them.
# Time: O(n) | Space: O(n)

# METHOD 2: Using Last Occurrence (Single Traversal)
# Logic: Track the latest indices of x and y. Whenever one
# appears, compare its index with the latest opposite element.
# Time: O(n) | Space: O(1)

# CONCLUSION:
# Method 2 is optimal because it finds the minimum distance
# in a single traversal without storing occurrence indices.

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# ** VVI
# Problem: Given an integer array and a target average K,
# find the length of the longest contiguous subarray whose average is exactly K.
#
# Input:
# arr = [1, 2, 3, 4, 5]
# K = 3
#
# Output: 5
# --------------------------------------------------------------------------------------------
# * Mathematical Thinking (Ossm)
# Core Idea:
# To find the longest subarray with average == k:
# (x1 + x2 + ... + xn) / n = k  =>  (x1 - k) + (x2 - k) + ... + (xn - k) = 0
# Transforming the Problem
#       From : Longest Subarray with average of k
#       To   : Longest Subarray with sum of 0

# Subtracting k from each element turns "average == k" into "sum == 0".
# If prefix_sum repeats at index i and j, the subarray (i+1 .. j) sums to 0.
def longest_subarray(arr,k):
    prefix_sum = 0
    first_index = {0:-1}
    max_len = 0

    for i,value in enumerate(arr):
        prefix_sum += value - k

        if prefix_sum in first_index:
            max_len = max(max_len, i - first_index[prefix_sum])
        else:
            first_index[prefix_sum] = 1

    return max_len
print(longest_subarray([1, 2, 3, 4, 5], 3))

#! Why `first_index = {0: -1}`?
# `0`: Acts as a starting baseline before reading any elements (initial sum is `0`).
# `-1`: Represents the index right before index `0`. 
#   If a subarray from index `0` to `i` sums to `0`, the length formula `i - first_index[0]` 
#   calculates `i - (-1) = i + 1` (the exact element count).

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a circular array, select elements such that no two selected elements are adjacent.
# The first and last elements are also considered adjacent. Find the maximum possible sum.
#
# Input:
# [2, 3, 2]
#
# Output: 3
# --------------------------------------------------------------------------------------------
# I will go by Indexes e.g. 0 1 2 3 4 5 --> take either 1,3,5 or, 0,2,4 ❌ Wrong?
# Why ? we are allowed to skip multiple to give maximum sum
arr = [10, 1, 1, 10, 1, 1]              # ans = 20 
# * How to Solve ? -> House Robber II pattern
# First I am getting linear max sum of elements of array if elements are not adjacent

def linear_max_sum(arr):
    prev1 = 0                   # max_sum we could get upto immediate previous element
    prev2 = 0                   # max_sum we could get upto 1 element back
    for value in arr:
        current = max(prev1,prev2+value)            # we can sum with prev2 but not with prev1
                                                    # now current will be assigned to greater one
        prev2 = prev1
        prev1 = current
    return prev1

# Problem : In circular array is we can't take 0 and n-1 together so we will break and check in both
def circular_max_sum(arr):
    n = len(arr)

    if n == 0:
        return 0
    if n == 1:
        return arr[0]
    
    return max(
        linear_max_sum(arr[:-1]),
        linear_max_sum(arr[1:])
    )
print(circular_max_sum([2, 3, 2]))
print(circular_max_sum([10, 1, 1, 10, 1, 1]))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an array, count all contiguous subarrays whose first and last elements are equal.
#
# Input:
# [1, 2, 1]

# Output: 4 {[1], [2], [1], [1,2,1]}
# --------------------------------------------------------------------------------------------
def longest_subarray(arr):
    first_occurance = {}
    count = 0

    for i,value in enumerate(arr):
        if value in first_occurance:
            count += 1
        else:
            first_occurance[value] = i
    return count
print(longest_subarray([1,2,1]), "Wrong")
print(longest_subarray([1,1,1]), "Wrong")
# ❌ Wrong ?
# 1. It misses Single element pair
# 2. Counts only pairs with first occurances  [1,1,1]  --> (0,1) (0,2); but missing (1,2)

# --------------------------------------------------------------------
# Rather than storing first_occ index, i will store frequency of every eleme
# For every element if same element exist 1 time before it can generate 1(for itself) + 1 (with another) = 2 subarray
# IF same element exist 3 time before it can generate 1(for itself) + 3(with others) = 4 combinations
def longest_subarray(arr):
    freq = {}
    count = 0

    for value in arr:
        seen_before = freq.get(value,0)                 # * Good exception than for loop
        count = count + 1 + seen_before             # 1 for element itself + no. of times it appeared earlier

        # Updating the frequence
        freq[value] = seen_before + 1
        
    return count
print(longest_subarray([1,2,1]))
print(longest_subarray([1,1,1]))

# ---------------------------------------------------------------------------
# * More Mathematical Logic
# If a element exist k times in a array; it can generate k(k+1)/2 valid subarray total
# I will count every elements no. of frequency first then how much every element can combine
def longest_subarray(arr):
    freq = {}
    count = 0

    for value in arr:
        freq[value] = freq.get(value, 0) + 1
    
    for freq in freq.values():
        count += freq * (freq+1) // 2
    
    return count
print(longest_subarray([1,2,1]))
print(longest_subarray([1,1,1]))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an array, find the length of the smallest contiguous subarray
# that contains every distinct element present in the complete array.
#
# Input:
# [1, 2, 2, 3, 1, 4, 2]
#
# Output: 4 [2,3,1,4]
# --------------------------------------------------------------------------------------------
# Make it set and give length -- ❌ Wrong ? --> It will not give contiguous subarray length
# window -- next is not in window but in set add; previous in window remove
# In that window minimum of 4 is needed
def long_every_ele_subarray(arr):
    distinct_ele = list(set(arr))
    n = len(distinct_ele)

    window = arr[:n]
    min_len = float('inf')
    
    for i in range(n,len(arr)):
        window.append(arr[i])
        if window[0] in window[1:]:
            window = window[1:]
        if len(window) == len(set(window)):
            min_len = min(min_len, len(window))
    return min_len
        
        
print(long_every_ele_subarray([1, 2, 2, 3, 1, 4, 2]), "Wrong")
# ❌ Wrong ? 
# 1. there can be repeated element so len(window) == len(set(window)) wrong?
# 2. window shrink only one per step...if it's [1,1,2,1] -- it will fail
# 3. right at first if 4 is minimum we will not get

def long_every_ele_subarray(arr):
    distinct_ele = list(set(arr))
    n = len(distinct_ele)

    window = arr[:n]
    min_len = float('inf')

    if len(set(window)) == n:                           # If first window is itself then no need to worry
        return n
    
    for i in range(n,len(arr)):
        window.append(arr[i])                           # Adding the Next Element

        while window[0] in window[1:]:                          # Shrinking from front if it's duplicate
                window = window[1:]
                
        if len(set(window)) == n:                       # If in that window no. of distinct is 4 then done..
            min_len = min(min_len, len(window))
        
    return min_len
print(long_every_ele_subarray([1, 2, 2, 3, 1, 4, 2]))  # Output: 4
print(long_every_ele_subarray([1, 2, 3, 4]))           # Output: 4
print(long_every_ele_subarray([1, 1, 2, 3]))           # Output: 3

# ? Problem : Slicing list inside and Set(window) inside a loop --> O(n2)
# --------------------------------------------------------------------------------------
# Method 2: Updated Sliding Window
# Rather than checking everytime inside sliced window; count frequencies and do the same

def long_every_ele_subarray(arr):
    distinct_len = len(set(arr))
    freq = {}                           # Check freq of each element in current window
    left = 0                            # By using this one after one i will shrink window from leftside

    min_len = len(arr)

    for right,value in enumerate(arr):
        freq[value] = freq.get(value,0) + 1         # Expanding window to the right and counting frequencies

        while len(freq) == distinct_len:            # i.e, all distinct elements has came in window
            min_len = min(min_len, right-left+1)    # Checking min len in first, b/c may be at last all will
                                                    # not be distinct

            left_value = arr[left]
            freq[left_value] -= 1

            if freq[left_value] == 0:
                del freq[left_value]
            left += 1