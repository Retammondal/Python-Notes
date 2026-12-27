print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array nums containing a permutation of integers from 0 to n-1,
# construct a new array such that:
#
# ans[i] = nums[nums[i]]
#
# Input: [0, 2, 1, 5, 3, 4]
# Output:
# --------------------------------------------------------------------------------------------
def operation(nums):
    n = len(nums)
    result = [0] * n
    for i in range(n):
        result[i] = nums[nums[i]]
    return result
print(operation([0, 2, 1, 5, 3, 4]))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two integers n and start, create an array where:
# nums[i] = start + 2i
# Return the bitwise XOR of all elements.
#
# Input:
# n = 5
# start = 0
# Output : 8
# --------------------------------------------------------------------------------------------

def bitwiseXOR(n,start):
    bit = 0
    for i in range(n):
        bit ^= start+(2*i)
    return bit
print(bitwiseXOR(5,0))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer n, return an array containing n unique integers whose sum is zero.
#
# Input: 5
# Output: [-2, -1, 0, 1, 2]
# --------------------------------------------------------------------------------------------
def createArray(inp):
    n = inp // 2
    result = []
    for i in range(1,n+1):
        result.extend([-i,i])
    if inp % 2 == 1:
        result.append(0)
    return sorted(result)
print(createArray(5))
print(createArray(6))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: An element at index i (using 1-based indexing) is special if i divides the length of the array.
# Return the sum of squares of all special elements.
#
# Input: [1, 2, 3, 4]
# --------------------------------------------------------------------------------------------
def special_element(arr):
    total = 0
    for i in range(len(arr)):
        if len(arr) % (i+1) == 0:
            total += (arr[i]**2)
    return total
print(special_element([1,2,3,4]))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array,
# determine whether it was originally sorted in non-decreasing order and then possibly rotated.
#
# Input: [3, 4, 5, 1, 2]
# Output: True
# --------------------------------------------------------------------------------------------
# Increasing...where it's got decreased find that point then just add rest to front
def check(nums):
    count = 0
    for i in range(1,len(nums)):
        if nums[i] < nums[i-1]:
            count += 1
    return count == 0 or (count == 1 and nums[-1] <= nums[0])
print(check([3, 4, 5, 1, 2]))
print(check([2, 1, 3, 4]))

# ----------------------------------------------------------
# Method 2 :
def check(nums):
    count = 0
    for i in range(len(nums)):
        if nums[i] > nums[(i+1) % len(nums)]:
            count += 1
    return count <= 1
print(check([3, 4, 5, 1, 2]))
print(check([2, 1, 3, 4]))

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# ! Dynamic Programming
# Problem: You are given an array cost, where cost[i] represents the cost of stepping on the ith stair.
# You can climb either one or two steps at a time. Find the minimum cost required to reach the top.
#
# Input: [10, 15, 20]
# Output : 15
# --------------------------------------------------------------------------------------------
# You can climb 1 or 2 stairs at a time.
# You pay the cost of every stair you land on.
# You can start at stair 0 or stair 1.
# Your goal is to reach the top with the minimum total cost.
# * Key idea: At every position, choose the cheaper of the two possible ways to reach it.
def min_cost(cost):
    n = len(cost)

    dp = [0] * (n+1)
    for i in range(2,n+1):
        one_step = dp[i-1] + cost[i-1]
        two_step = dp[i-2] + cost[i-2]

        dp[i] = min(one_step, two_step)
    return dp[n]
print(min_cost([10, 15, 20]))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two strings, merge them by adding characters alternately,
# starting with the first string. If one string is longer,
# append its remaining characters at the end.
#
# Input:
# word1 = "abc"
# word2 = "pqr"
#
# Output:
# --------------------------------------------------------------------------------------------
from itertools import zip_longest
a = [1, 2, 3, 4, 5]
b = [10, 20, 30]
print(list(zip_longest(a,b, fillvalue="")))         # [(1, 10), (2, 20), (3, 30), (4, ''), (5, '')]

def string_operation(s1,s2):
    result = ""
    for ch1,ch2 in zip_longest(s1,s2,fillvalue=""):
        result += ch1 + ch2
    return result
print(string_operation('abc', 'pqr'))
print(string_operation('abcde', 'pqr'))
print(string_operation('abc', 'pqrde'))