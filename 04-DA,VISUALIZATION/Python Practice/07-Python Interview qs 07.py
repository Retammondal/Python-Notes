print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array banned, an integer n, and a maximum allowed sum maxSum,
# select as many distinct integers as possible from the range [1, n]
# without selecting banned numbers or exceeding maxSum.
#
# Input:
# banned = [1, 6, 5]
# n = 5
# maxSum = 6
#
# Output:
# --------------------------------------------------------------------------------------------
def select_num(banned,n,maxSum):
    banend_set = set(banned)

    total = 0
    count = 0

    for i in range(1,n+1):
        if i not in banned:
            if total + i <= maxSum:
                total += i
                count += 1
            else:
                break

    return count
print(select_num([1, 6, 5], 5, 6))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given an integer n. Construct an array containing the first n positive odd numbers.
# In one operation,
# you can increase one element by 2 and decrease another element by 2.
# Find the minimum number of operations needed to make all elements equal.
#
# Input: n = 3
# --------------------------------------------------------------------------------------------
# if n is odd = 3 --> 1,3,5 --> 2 operation
# if n is odd  = 5 --> 1,3,5,7,9 --> 6 operation
# If increase +2 together -2 is needed
# Go nearby it's middle element
# of it's middle element in left if there is 5 nums --> 1+2+3+4+5 = 15 operations needed n(n+1)/2
def operation_sindoor(n):
    if n % 2 == 0:                  # Not possible
        return -1

    mid = (n-1) // 2                    # n --> len(array) 
                                    # considering 0,1,2,...(index like)
    left_count = mid
    right_count = n - mid - 1

    total_changes = (
        left_count * (left_count + 1) // 2
        + right_count * (right_count + 1) // 2
    )
    return total_changes // 2
print(operation_sindoor(3))
print(operation_sindoor(5))


print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Very Good, learnt math.ceil and optimizing a method by 'Binary Search')
# Problem: Given an array of positive integers and a threshold,
# find the smallest positive divisor such that the sum of the ceiling of each array element
# divided by the divisor is less than or equal to the threshold.
#
# Input:
# nums = [1, 2, 5, 9]
# threshold = 6
#
# Output:
# --------------------------------------------------------------------------------------------
# Hint :
# Divide every element of nums by that divisor.
# Round each result UP using ceil().
# Add all the rounded values.
# Check whether the sum is ≤ 6.

import math
def find_divisor(nums, threshold):
    divisor = 1
    while True:
        total = sum(math.ceil(num/divisor) for num in nums)

        if total <= threshold:
            return divisor
        divisor += 1
print(find_divisor([1, 2, 5, 9], 6))
# print(find_divisor([1, 2, 5, 9], 3))                  # ❌ Infinite Loop

# ❌ Problem with this : what if 1,2,3,4 --> 3 ==> Create a Infinite Loop
# WHY? Even with a very large divisor, ceil contributes at least 1.

def find_divisor(nums, threshold):
    if threshold < len(nums):
        return -1

    divisor = 1
    while True:
        total = sum(math.ceil(num/divisor) for num in nums)

        if total <= threshold:
            return divisor
        divisor += 1
print(find_divisor([1, 2, 5, 9], 6))
print(find_divisor([1, 2, 5, 9], 3)) 

# --------------------------------------------------------
# Method 2 :
# * Divisor range can only be [1,max(nums)]
# Why ? -- after max(nums) every will give 1 only so no need to go further..
def find_divisor(nums,threshold):
    for divisor in range(1,max(nums) + 1):
        total = sum(math.ceil(num/divisor) for num in nums)
        if total <= threshold:
            return divisor
    return -1
print(find_divisor([1, 2, 5, 9], 6))
print(find_divisor([1, 2, 5, 9], 3)) 

# ------------------------------------------------------
# * Method 3 : Optimizing the Same Approach(Binary Search)
# We know our divisors 1,2,3,4,....,max(nums)
# Currently we are checking for every divisor...we can check middle divisor and check
def find_divisor(nums, threshold):
    if threshold < len(nums):
        return -1

    left = 0
    right = max(nums)
    
    while left < right:
        mid = (left + right) // 2
        total = sum(math.ceil(num/mid) for num in nums)
        if total <= threshold:
            right = mid
        else:
            left = mid + 1
    return left
print(find_divisor([1, 2, 5, 9], 6))
print(find_divisor([1, 2, 5, 9], 3)) 

# =====================================================================
# * Mathematical Concept :
# Ceiling Division : Rounds division result UP to the nearest integer.
# Floor Division   : Rounds division result DOWN to the nearest integer.
#
# Formula (positive integers):
# (num + divisor - 1) // divisor == math.ceil(num / divisor)
#
# Example:
# 10 / 3 = 3.333...
# 10 // 3 = 3       (Floor)
# (10 + 3 - 1) // 3 = 4  (Ceiling)
# =====================================================================


print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array of positive integers,
# find the total number of elements that have the maximum frequency.
#
# Input: [1, 2, 2, 3, 1, 4]
# Output: 4
# --------------------------------------------------------------------------------------------
# freq.most_common() --> [(1, 2), (2, 2), (3, 1), (4, 1)]
from collections import Counter
def most_freq(nums):
    freq = Counter(nums)
    maximum = max(freq.values())

    total = 0
    for value in freq.values():
        if value == maximum:
            total += value
    return total
print(most_freq([1, 2, 2, 3, 1, 4]))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Did all on own but get good clean approach)
# Problem: You are given a circular array code and an integer k.
# - If k > 0, replace every element with the sum of the next k elements.
# - If k < 0, replace every element with the sum of the previous |k| elements.
# - If k == 0, replace every element with zero.
#
# Input:
# code = [5, 7, 1, 4]
# k = 3
# --------------------------------------------------------------------------------------------
# Method 1 :
# Circular Array
# [5,7,1,4,5,7,1,4]
def operation(code,k):
    arr = code + code
    n = len(code)
    for i in range(len(code)):
        if k > 0 :
            code[i] = sum(arr[i+1:i+k+1])
            continue
        elif k < 0:
            code[i] = sum(arr[n+k+i:n+i])           # k is already -ve so n+k ~ n-k
            continue
        else:
            code[i] = 0
    return code
print(operation([5, 7, 1, 4], 3))
print(operation([5, 7, 1, 4], -3))
print(operation([5, 7, 1, 4], 0))

# --------------------------------------------------------
# * Method 2 :
# Storing sum of next k elements
# * Problem : Circular; use index % len(arr) --> if index finishes it will start again from 0 -> BEUTIFUL
def operation(code,k):
    n = len(code)
    result = []

    for i in range(n):
        total = 0
        if k > 0:
            for j in range(1,k+1):
                # total += code[i+j]                # * Fails in Circular
                total += code[(i+j) % n]
        elif k < 0:
            for j in range(1, abs(k) + 1):
                total += code[(i-j) % n]
        result.append(total)
    
    return result
print(operation([5, 7, 1, 4], 3))
print(operation([5, 7, 1, 4], -3))
print(operation([5, 7, 1, 4], 0))

# ----------------------------------------------------------
# * Method 3 : Sliding Window
# HINT :
# Remove the element leaving the window.
# Add the new element entering the window.
# Store the updated sum.
def operation(code,k):
    n = len(code)

    if k == 0:
        return [0] * n

    right_window = sum(code[:k % n])
    left_window = sum(code[k % n:])
    result = []
    for i in range(n):
        if k > 0:
            right_window -= code[i]
            right_window += code[(i+k) % n]
            result.append(right_window)
        elif k < 0:
            result.append(left_window)
            left_window += code[i]
            left_window -= code[(i+k) % n]

    return result
print(operation([5, 7, 1, 4], 3))
print(operation([5, 7, 1, 4], -3))

# ==================================================================
# METHOD 1: Circular Array Using Concatenation
# Logic: Duplicate the original array to handle circular traversal.
# For positive k, take the next k elements using slicing.
# For negative k, take the previous |k| elements using slicing.
# Calculate their sum for every position.
# Time: O(n * |k|) | Space: O(n)

# METHOD 2: Circular Array Using Modulo (%)
# Logic: Traverse every position and calculate the sum of the
# next k or previous |k| elements.
# Use index % n to handle circular movement.
# Time: O(n * |k|) | Space: O(n)

# METHOD 3: Sliding Window
# Logic: Calculate the initial window sum.
# For positive k, remove the outgoing element and add the
# incoming element to update the next window.
# For negative k, perform the reverse operation.
# Store each updated sum in the result.
# Time: O(n) | Space: O(n)
# ==================================================================

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given a 2D array where each row contains:
# - Number of boxes.
# - Number of units in each box.
# You also have a truck that can carry at most truckSize boxes. Find the maximum total number of units you can load.
#
# Input:
# boxTypes = [[1, 3], [2, 2], [3, 1]]
# truckSize = 4
# --------------------------------------------------------------------------------------------
# What if we sort boxTypes based on Quantity
def max_units(boxTypes, truckSize):
    boxTypes.sort(key=lambda x: x[1], reverse=True)             # Sort by units high first
    # print(boxTypes)
    max_units = 0
    max_boxes = 0
    capacity = truckSize

    i = 0
    while i < len(boxTypes) and capacity > 0:
        boxes,unit_per_box = boxTypes[i]
        take = min(boxes,capacity)          # if capacity < boxes we have to take that
        max_units += take * unit_per_box
        max_boxes += take
        capacity -= take
        i += 1
    return (max_boxes, max_units)
print(max_units([[1, 3], [2, 2], [3, 1]], 4))

# -------------------------------------------------
# Method 2 :
def max_units(boxTypes, truckSize):
    boxTypes.sort(key=lambda x:x[1], reverse=True)

    max_units = 0
    max_boxes = 0
    capacity = truckSize

    for boxes,units in boxTypes:
        take = min(boxes,capacity)

        max_units += take * units
        max_boxes += take
        capacity -= take

        if capacity == 0:
            break
    return (max_boxes, max_units)
print(max_units([[1, 3], [2, 2], [3, 1]], 4))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given two arrays:
# - startTime: Time when each student starts homework.
# - endTime: Time when each student finishes homework.
# Given a query time, count how many students are doing homework at that time.
#
# Input:
# startTime = [1, 2, 3]
# endTime = [3, 2, 7]
# queryTime = 4
#
# Output:
# --------------------------------------------------------------------------------------------
def active_students(start,end,query):
    count = 0
    for i in range(len(start)):
        if query <= end[i] and query >= start[i]:
            count += 1
    return count
print(active_students([1, 2, 3], [3, 2, 7], 4))

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given a list of items. Every item contains three attributes:
# 1. Type
# 2. Color
# 3. Name
# Given a rule key and a rule value, count how many items match the rule.
#
# Input:
items = [
    ["phone", "blue", "pixel"],
    ["computer", "silver", "lenovo"],
    ["phone", "gold", "iphone"]
]

ruleKey = "color"
ruleValue = "silver"
#
# Output:
# --------------------------------------------------------------------------------------------
def operation_sindoor(items,ruleKey,ruleValue):
    index = {
        'type' : 0,
        'color' : 1,
        'name' : 2
    }
    count = 0
    position = index[ruleKey]
    for item in items:
        if item[position] == ruleValue:
            count += 1
    return count
print(operation_sindoor(items,"color", "silver"))
print(operation_sindoor(items,"type", "phone"))