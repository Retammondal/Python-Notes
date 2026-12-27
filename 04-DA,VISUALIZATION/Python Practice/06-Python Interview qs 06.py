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

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given two arrays:
# - g: Minimum cookie size required by each child.
# - s: Available cookie sizes.
# Each child can receive at most one cookie, and a child is satisfied if the cookie size is greater than or equal to their requirement.
#
# Find the maximum number of children who can be satisfied.
#
# Input:
g = [1, 2, 3]
s = [1, 1]
#
# Output:
# --------------------------------------------------------------------------------------------
# We will iterate through g and check if it's or greate present in s
def satisfied_childrens(required,available):
    available.sort()     
    required.sort()       
    max_satisfied = 0
    i = 0               # pointer for cookies
    j = 0               # pointer for children
    while i < len(available) and j < len(required):
        if required[j] <= available[i]:
            max_satisfied += 1
            i += 1
            j += 1
        i += 1
    return max_satisfied
print(satisfied_childrens([1,2,3],[1,1]))
print(satisfied_childrens([1,2], [1,2,3]))
        
print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# !
# Problem: Given an array of numbers, determine whether you can rearrange its elements to form an arithmetic progression.
# An arithmetic progression is a sequence where the difference between consecutive elements is always the same.
#
# Input:
# arr = [3, 5, 1]
# --------------------------------------------------------------------------------------------
def is_arithmetic(nums):
    nums.sort()
    common_diff = nums[1]-nums[0]
    for i in range(2,len(nums)):
        if nums[i] - nums[i-1] != common_diff:
            return False
    return True
print(is_arithmetic([3, 5, 1]))

# ---------------------------------------------------
# Method 2 : 
# arr = [3, 7, 11, 15, 19]
# common_difference = (max-min) // (n-1)                        --> Formula
# That doesn't gurantee it's in AP; arr = [3, 7, 10, 15, 19]
# We have to explicitly check if every element is > common_difference







def is_arithmetic_linear(nums):
    n = len(nums)
    if n <= 2:
        return True

    min_val = min(nums)
    max_val = max(nums)

    if (max_val - min_val) % (n - 1) != 0:
        return False

    diff = (max_val - min_val) // (n - 1)
    if diff == 0:
        return True  # all elements are equal

    seen = set(nums)
    return all(min_val + i * diff in seen for i in range(n))


print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array representing the change in altitude between consecutive points,
# calculate the maximum difference between the highest and lowest altitude reached.
#
# gain = [-5, 1, 5, 0, -7]
# Output: 7
# --------------------------------------------------------------------------------------------
# Start with altitude = 0.
# Loop through gain.
# Add each gain to the current altitude.
# Track the highest and lowest altitude reached.
def max_difference_altitude(gain):
    altitude = 0
    highest = 0
    lowest = 0
    for g in gain:
        altitude += g
        highest = max(highest, altitude)
        lowest = min(lowest, altitude)
    return highest - lowest
print(max_difference_altitude([-5, 1, 5, 0, -7]))

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an array of positive integers,
# find the maximum sum of two numbers having the same digit sum.
# Return -1 if no such pair exists.
#
# nums = [18, 43, 36, 13, 7]
# Output:
# --------------------------------------------------------------------------------------------
# Method 1 :
# Dictionary of frequency same digit sum numbers...
# Check maximum sum among them.
from collections import defaultdict
from itertools import combinations
def operation(nums):
    def digit_sum(num1):
        num = str(num1)
        total = 0
        for i in num:
            total += int(i)
        return total
    digit_sum_freq = defaultdict(list)              # {9: [18, 36], 7: [43, 7], 4: [13]}
    
    for num in nums:
        digit_total = digit_sum(num)
        digit_sum_freq[digit_total].append(num)
    
    max_sum = -1
    for values in digit_sum_freq.values():
        if len(values) < 2:
            continue
        max_value = max(a+b for a,b in combinations(values,2))
        max_sum = max(max_sum, max_value)
    return max_sum
    
print(operation([18, 43, 36, 13, 7]))

# ------------------------------------------------------------
# Method 2 :
# Without storing in freq we can directly check by combinations if digit sum same
def operation(nums):
    def digit_sum(num1):
        num = str(num1)
        total = 0
        for i in num:
            total += int(i)
        return total
    max_value = max(a+b for a,b in combinations(nums,2) if digit_sum(a) == digit_sum(b))
    return max_value
    
print(operation([18, 43, 36, 13, 7]))

# ------------------------------------------------------------
# * Method 3 :
# * HINT
# What if you store only the largest number encountered for each digit sum?
# nstead of storing all numbers with the same digit sum, store only the largest number for each digit sum.
def operation(nums):
    def digit_sum(num):
        total = 0
        while num:
            total += num % 10           # Add last digit of num
            num //= 10                  # Store the rest numbers in num
        return total
    max_digit_sum = {}
    max_sum = -1
    for num in nums:
        d = digit_sum(num)
        if d in max_digit_sum:
            max_sum = max(max_sum, max_digit_sum[d]+num)
            max_digit_sum[d] = max(max_digit_sum[d],num)
        else:
            max_digit_sum[d] = num
    return max_sum

print(operation([18, 43, 36, 13, 7]))

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given an array pref,
# where each element represents the XOR of all original array elements up to that position.
# Reconstruct the original array.
#
# Input: [5, 2, 0, 3, 1]
# Output: [5, 7, 2, 3, 2]
# --------------------------------------------------------------------------------------------
# 5 ^ 2 = 7
def xor_match(arr):
    final_arr = [arr[0]]
    for i in range(1,len(arr)):
        num = arr[i] ^ arr[i-1]
        final_arr.append(num)
        
    return final_arr
print(xor_match([5, 2, 0, 3, 1]))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Nice Implementation)
# Problem: Given two strings, find the largest string that can be repeated to construct both strings completely.
#
# Input:
# str1 = "ABCABC"
# str2 = "ABC"
# --------------------------------------------------------------------------------------------
# Method 1 : BruteForce
# Start from first of both and go untill they are common then multiply and check
def construct(str1,str2):
    if not str1 or not str2:
        return False
    i = 0
    common = ""
    ans = None
    while i < len(str1) and i < len(str2) and str1[i] == str2[i]:
        common += str1[i]
        if ((len(str1) // len(common)) * common == str1) and (len(str2) // len(common)) * common == str2:
            ans = common
        i += 1
    return False if ans == None else ans
print(construct("ABCABC", "ABC"))   # ('ABC', 3)
print(construct("ABCABC", "ABAB"))  # False
print(construct("ABABAB", "ABAB"))  # ('AB', 2)
print(construct("AAAAAAAAA", "AAA"))  # ('AB', 2)

# -------------------------------------------------
# * Method 2 :
# Find the GCD of both string lengths.
# Take that many characters from the beginning of str1.
# Check whether repeating that substring reconstructs both strings exactly.
# ? Doubt : How GCD Will work let say half of it's is repeating?
# If both strings are made by repeating the same substring, they share a common repeating pattern. 
# The longest possible common repeating block has length equal to the GCD of their lengths.

import math
def construct(str1,str2):
    if not str1 or not str2:
        return False

    if str1 + str2 != str2 + str1:              # Check if repeating also creating or not
        return False
    longest = math.gcd(len(str1), len(str2))
    return (str1[:longest])
print(construct("ABCABC", "ABC"))   # ('ABC', 3)
print(construct("ABCABC", "ABAB"))  # False
print(construct("ABABAB", "ABAB"))  # ('AB', 2)
print(construct("AAAAAAAAA", "AAA"))  # ('AB', 2)

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given two strings,
# determine whether you can make the first string equal to the second
# by swapping exactly two characters in the first string.
#
# Input:
# s = "ab"
# goal = "ba"
#
# Output:
# --------------------------------------------------------------------------------------------
def swap_only_two(string,goal):
    if len(string) != len(goal):
        return False
    if string == goal:                                  # It means both are equal
        return len(set(string)) < len(goal)                 # Now if s has repeated characters we can actually swap 2

    s = list(string)
    i = 0
    swaps = 0
    while i < len(s):
        if s[i] != goal[i]:
            j = len(s)-1
            while j>i and s[j] != goal[i]:
                j -= 1
            if j == i:                      # No Match Found
                return False
            s[i],s[j] = s[j],s[i]
            swaps += 1
            if swaps > 1:
                return False
        i += 1

    return "".join(s) == goal

print(swap_only_two("aa", "aa"))  # True
print(swap_only_two("ab", "ab"))  # False.
print(swap_only_two("abcd", "abdc"))  # True
print(swap_only_two("abcd", "badc"))  # False
print(swap_only_two("ab", "ba"))      # True

# --------------------------------------------------------
# Method 2 :
# Rather than changing the string we can also check how many differences are present
# If differences is 2 and are equal on swap then ans - True
def swap_only_two(string,goal):
    if len(string) != len(goal):
        return False
    if string == goal:
        return len(set(string)) < len(goal)
    
    difference = []
    for i in range(len(string)):
        if string[i] != goal[i]:
            difference.append(i)
        if len(difference) > 2:
            return False
    i,j = difference
    return string[i] == goal[j] and string[j] == goal[i]
print(swap_only_two("aa", "aa"))  # True
print(swap_only_two("ab", "ab"))  # False.
print(swap_only_two("abcd", "abdc"))  # True
print(swap_only_two("abcd", "badc"))  # False
print(swap_only_two("ab", "ba"))      # True

print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a pattern and a sentence,
# determine whether the sentence follows the same character-to-word pattern.
#
# Input:
# pattern = "abba"
# s = "dog cat cat dog"
#
# Output:
# --------------------------------------------------------------------------------------------
def pattern(s,pattern):
    words = s.split()
    if len(words) != len(pattern):
        return False

    mapped = {}
    used_word = set()               # So that used word should not be mapped again
    for ch,word in zip(pattern, words):
        if ch not in mapped:
            if word in used_word:
                return False
            mapped[ch] = word
            used_word.add(word)
        elif mapped[ch] != word:
            return False
    return True
print(pattern("dog cat cat dog", "abba"))
print(pattern("dog dog dog dog", "abba"))

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# !
# Problem: Convert a Roman numeral into an integer.
#
# Symbol   Value
# I        1
# V        5
# X        10
# L        50
# C        100
# D        500
# M        1000
#
# Input: "MCMXCIV"
# Output: 
# --------------------------------------------------------------------------------------------


print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Concept cleared about Python slicing)
# Problem: Given a string and an integer k,
# reverse the first k characters for every block of 2k characters,
# starting from the beginning.
#
# Input:
# s = "abcdefg"
# k = 2
# --------------------------------------------------------------------------------------------
# If at least k characters remain, reverse the first k.
# If fewer than k characters remain, reverse all remaining characters.
# Leave the next k characters unchanged.

# Method 1 :
def string_operation(s,k):
    updated_s = ""
    i = 0
    while i < len(s)-2*k:
        updated_s += s[i:i+k][::-1]
        updated_s += s[i+k:i+2*k]
        i += k*2

    remaining_ch = len(s)-i
    if remaining_ch <= k:
        updated_s += s[i:i+k][::-1]
    else:
        updated_s += s[i:i+k][::-1]
        updated_s += s[i+k:]
    
    return updated_s
print(string_operation('abcdefg', 2))

# -------------------------------------------------------
# Method 2 :
# * I was thinking Out of index will give error --> But NO! Python handles it beutifully
def string_operation(s, k):
    updated_s = ""
    i = 0

    while i < len(s):
        updated_s += s[i:i+k][::-1]
        updated_s += s[i+k:i+2*k]
        i += 2*k
    return updated_s

print(string_operation("abcdefg", 2))
# bacdfeg

# ----------------------------------------------------------
# Method 3 :
def string_operation(s,k):
    updated_s = ""
    for i in range(0, len(s), 2*k):
        updated_s += s[i:i+k][::-1]
        updated_s += s[i+k:i+2*k]
    return updated_s
print(string_operation('abcdefg', 2))

# ======================================================================================
# * Python Slicing: Out-of-Range Index
# Slicing never raises an IndexError if the start or stop index exceeds the string length.
# Python automatically limits the slice to the available characters.
# If the starting index is beyond the string length, it returns an empty string.

char = "RET"

print(char[:5])     # "RET"
print(char[5:10])   # ""
print(char[1:100])  # "ET"
print(char[10:])    # ""

# Note: Direct indexing (char[5]) raises IndexError, but slicing (char[5:10]) does not.
# ======================================================================================