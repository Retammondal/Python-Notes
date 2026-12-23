print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given 3n piles of coins.
#
# In each round:
# - Alice picks the pile with the maximum number of coins.
# - You pick the second-largest pile.
# - Bob picks the smallest pile.
# Repeat until all piles are distributed.
#
# Find the maximum number of coins you can collect. Alice can collect; Bob can collect
#
# Input:
# piles = [2, 4, 1, 2, 7, 8]
# Output : 7 + 2 = 9
# --------------------------------------------------------------------------------------------
# Without removing everytime...we can track by 3 pointer after sorting
# 3n piles already said..it means every one will get one
def coin_collection(piles):
    piles.sort()
    i = 0
    j = len(piles) - 2              # 2nd largest
    k = len(piles) - 1

    my_coins = []
    alice_coins = []
    bob_coins = []

    while i < j:
        my_coins.append(piles[j])
        alice_coins.append(piles[k])
        bob_coins.append(piles[i])
        i += 1
        j -= 2
        k -= 2
    
    # print(bob_coins, alice_coins, my_coins)
    return sum(alice_coins), sum(my_coins), sum(bob_coins)
print(coin_collection([2, 4, 1, 2, 7, 8]))
print(coin_collection([9, 8, 7, 6, 5, 1, 2, 3, 4]))

# I know i can also sum rather than storing in array but it was just to check who gettin which one

# ------------------------------------------------
# Method 2 :
# Simple len(piles)//3 can give
def coin_collection(piles):
    piles.sort(reverse=True)
    n = len(piles) // 3         # If we have 6-- maximum i will get 2 only
    total = 0

    for i in range(1, n*2, 2):
        total += piles[i]
    return total
print(coin_collection([2, 4, 1, 2, 7, 8]))
print(coin_collection([9, 8, 7, 6, 5, 1, 2, 3, 4]))

# What if i want for all
def coin_collection(piles):
    piles.sort(reverse=True)
    n = len(piles)//3

    bob_coins = piles[-n:]
    alice_coins = piles[:n*2:2]
    my_coins = piles[1:n*2:2]

    return (bob_coins, alice_coins, my_coins)
print(coin_collection([2, 4, 1, 2, 7, 8]))
print(coin_collection([9, 8, 7, 6, 5, 1, 2, 3, 4]))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a binary array containing only 0 and 1,
# find the minimum number of swaps required to group all the 1s together.
#
# A swap can exchange any two positions.
#
# Input:
# data = [1, 0, 1, 0, 1]
#
# Output:
# --------------------------------------------------------------------------------------------
# If i use two pointer to take all the 1 to leftside
# min(take_all_to_leftside , len(data)-take_all_to_leftside)    ❌ Wrong Approach
# ✅ Right Method for taking all 1s to one side         ❌ Wrong for current things..
def binary_take_all_one(data):
    i = 0
    j = len(data)-1
    left_swaps = 0
    while i < j:
        if data[i] == 1:
            i += 1
        elif data[j] == 1:
            data[i],data[j] = data[j],data[i]
            left_swaps += 1
            j -= 1
        else:                       # * WHy else is needed in while loop?
                                    # if [0,0] neither if and elif matches it will go for continuous loop
            j -= 1
    
    right_swaps = len(data) - left_swaps

    return min(left_swaps, right_swaps)

print(binary_take_all_one([1, 0, 1, 0, 1]))              # 1
print(binary_take_all_one([0, 1, 1, 1, 0]))              # 0
print(binary_take_all_one([0, 0, 1, 0, 1, 1, 0, 0]))     # 1

# ------------------------------------------------
# Method : 
# * HINT : Use Sliding WIndow
# Every 0 inside the window needs to be replaced with a 1.
# Each replacement requires one swap.
# Find the window containing the minimum number of zeros.

def min_swaps(data):
    ones = sum(data)            # as 0+1 = 1
    # zeros = len(data) - ones

    if ones <= 1:
        return 0
    
    current_ones = sum(data[:ones])         # Taking window from first which have same no. of element as no.of ones
    maximum_ones = current_ones             # Getting minimum zeros ~ getting maximum ones
    
    for i in range(ones,len(data)):
        current_ones += data[i] - data[i-ones]
        maximum_ones = max(maximum_ones, current_ones)
    
    return ones - maximum_ones
print(min_swaps([1, 0, 1, 0, 1]))              # 1
print(min_swaps([0, 1, 1, 1, 0]))              # 0
print(min_swaps([0, 0, 1, 0, 1, 1, 0, 0]))     # 1

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array of positive integers,
# find the maximum sum of a subarray containing only unique elements.
#
# A subarray must contain consecutive elements.
#
# Input:
# nums = [4, 2, 4, 5, 6]
# --------------------------------------------------------------------------------------------
# Sliding Window...extend untill element not present in current subarray set...shrink untill present
def max_sum_subarray(nums):
    seen = set()
    max_sum = 0
    curr_sum = 0
    i = 0
    for right in nums:
        while right in seen:
            curr_sum -= nums[i]
            seen.remove(nums[i])
            i += 1
        curr_sum += right
        seen.add(right)
        max_sum = max(curr_sum, max_sum)
    return max_sum
print(max_sum_subarray([4, 2, 4, 5, 6]))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI (Learnt about Combinations..)
# Problem: Given an array of integers, choose four elements such that the product difference is maximized.
# The product difference is: (a*b) - (c*d)
# Find the maximum possible value.
#
# Input:
# nums = [5, 6, 2, 7, 4]
#
# Output:
# --------------------------------------------------------------------------------------------
# Have to find maximum a*b and minimum c*d --> to get difference maximized
def max_difference(nums):
    nums.sort()
    return (nums[-1]*nums[-2]) - (nums[0]*nums[1])

print(max_difference([5, 6, 2, 7, 4]))
print(max_difference([-5, -4, 1, 2, 3]))

# * This Method will fail if there is negative Numbers...
# We have to check this difference for every combinations possible
from itertools import combinations
def max_difference(nums):
    max_ans = float('-inf')

    for a,b,c,d in combinations(nums,4):            # Give all combination of 4
        max_ans = max(
            max_ans,
            abs(a*b - c*d),
            abs(a*c - b*d),
            abs(a*d - b*c)
        )
    return max_ans
print(max_difference([5, 6, 2, 7, 4]))
print(max_difference([-5, -4, 1, 2, 3]))


print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (learnt use of array.extend beautifully)
# Problem: You are given two arrays:
# - arr1: The array to be sorted.
# - arr2: Defines the relative order of some elements.
# Sort arr1 so that:
# 1. Elements appearing in arr2 follow the same order as in arr2.
# 2. Remaining elements appear at the end in ascending order.
#
# Input:
arr1 = [2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19]
arr2 = [2, 1, 4, 3, 9, 6]
# --------------------------------------------------------------------------------------------
# * Hint : 
# Check freq of arr1 and iterate through arr2 and set in result
from collections import Counter
def sort_array(arr1,arr2):
    freq_arr1 = Counter(arr1)
    result = []
    for num in arr2:
        if num in freq_arr1:
            result.extend([num] * freq_arr1[num])
            freq_arr1[num] = 0
    remaining = []
    for num,count in freq_arr1.items():
        remaining.extend([num] * count)     # no need to check != 0
    
    remaining.sort()
    result.extend(remaining)
    return result
print(sort_array(arr1,arr2))

# * CONCEPT :
# What if i want to extend in arr [1,2,3] with [4] with 3 times
# use arr.extend([4] * 3) ~ arr.extend([4,4,4])

    
