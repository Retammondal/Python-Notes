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

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string, find the character that appears consecutively the maximum number of times.
# If multiple characters have the same maximum run length, return the one whose longest run occurs first.
#
# Input:
# "aaabbccccdd"
#
# Output:4,c
# --------------------------------------------------------------------------------------------
def longest_repeat(arr):
    curr_run = 1
    max_chr = None
    max_run = 1
    for i in range(1,len(arr)):
        if arr[i] == arr[i-1]:
            curr_run += 1
            if curr_run > max_run:  # Strictly '>' preserves the first occurrence on ties
                max_run = curr_run
                max_chr = arr[i]
        else:
            curr_run = 1


    return (max_run,max_chr)
print(longest_repeat("aaabbccccdd"))
print(longest_repeat("aaaabbccccdd"))       # Output: (4, 'a') -> tie handled!

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Did own also but got a good method also)
# Problem: Given two strings,
# determine whether the second string can be obtained by rotating the first string.
#
# Input:
# s1 = "water"
# s2 = "terwa"
#
# Output:
# --------------------------------------------------------------------------------------------
# Method 1 :
def is_rotate(str1,str2):
    i = 0
    ans = False

    # EDGE CASES
    if len(str1) != len(str2):
        return False
    if str1 == str2:
        return True

    while i < len(str1):
        part1 = str1[:i]
        part2 = str1[i:]
        if part2+part1 == str2:
            ans = True 
            break
        i += 1
    return ans

print(is_rotate('water', 'terwa'))
print(is_rotate('water', 'trewa'))
print(is_rotate('', ''))
# Adding two cases prematurely...if both strings are equal in first...then obviously True
# If both's length are not equal they will obviously False always

# -------------------------------------------------------------------
# Method 2 : More Simplest method is sort and check if they both are equal
# ❌ Wrong : It will fail as it will not take the cases of unordered
def is_rotate(str1,str2):
    ans = False
    if len(str1) != len(str2):
        return False

    # str1.sort()
    # str2.sort()               # ! THis doen't work for Strings
    str1 = sorted(str1)
    str2 = sorted(str2)

    if str1 == str2:
        return True

print(is_rotate('water', 'terwa'))
print(is_rotate('water', 'trewa'))          # True❌ False✅
print(is_rotate('', '')) 

# -------------------------------------------------------------------------
# * Method 2 : Simplest Method (Mentos Zindagi)
# Check if str2 present in str1str1; e.g., waterwater; terwa yes it will be present and will take all circular cases
def is_rotate(str1,str2):
    if len(str1) == len(str2) and str2 in (str1+str1):
        return True
    else:
        return False
print(is_rotate('water', 'terwa'))
print(is_rotate('water', 'trewa'))
print(is_rotate('', ''))


# METHOD 1: Using String Slicing + Loop
# Logic: Try every possible rotation by splitting the string
# into two parts and swapping their positions.
# Time: O(n²) | Space: O(n)

# METHOD 2: Using String Concatenation
# Logic: Concatenate str1 with itself. If str2 exists inside
# the concatenated string and both lengths match, it's a rotation.
# Time: O(n) average | Space: O(n)

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string, determine whether every character appears exactly once.
# Give most simplified Version -- One Line
# --------------------------------------------------------------------------------------------
string = "retam"
string_set = set(string)
print("Yes" if len(string)==len(string_set) else "No")

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string, find the longest proper prefix that is also a suffix.
# The complete string itself is not allowed as the answer.
#
# Input:
# "abcab"
# --------------------------------------------------------------------------------------------
def longest_suffix_prefix(string):
    i = 0
    longest = 0
    while i < len(string)-1:            # why -1 we dont need to check for whole that's why
        if string[:i+1] == string[-(i+1):]:
            longest = i + 1
        i += 1
    return longest
print(longest_suffix_prefix("abcab"))
print(longest_suffix_prefix("abcababcab"))
print(longest_suffix_prefix("a"))
print(longest_suffix_prefix(""))

# But this is very complex

# ------------------------------------------------------------------------
# * VVI
# * Thinking : 
# We will grow our exisiting Window slowly from right --> and check if this string has any valid prefix=suffix
def longest_suffix_prefix_kmp(s):
    n = len(s)
    lps = [0] * n                           # lps[i] stores the length of the longest proper prefix of s[0..i]
                                            # that is also a suffix of s[0..i]. lps[0] is always 0.

    length = 0                              # 'length' tracks the length of the current matching prefix-suffix
                                            # (and also points to the next character in the prefix to compare)
    
    i = 1                                   # 'i' scans through the string from index 1 to n - 1
                                            # Why 1? => We will start the window from first 2

    while i < n:
        # Case 1: Characters match -> extend the current prefix-suffix
        if s[i] == s[length]:               # Here i = end of suffix; length = end of valid prefix
            length += 1
            lps[i] = length
            i += 1
            
        # Case 2: Mismatch -> fall back or move on
        else:
            if length != 0:
                length = lps[length - 1]    # Fall back to the previous longest valid prefix-suffix inside
                                            # the portion we already matched. Do NOT increment 'i' yet;
                                            # we will re-test s[i] against this shorter prefix on the next loop.
            
            else:
                lps[i] = 0                  # No active prefix match at all -> record 0 and move to next char
                i += 1

    # The last entry in lps holds the answer for the entire string
    return lps[-1] if n > 0 else 0

print(longest_suffix_prefix_kmp("abcab"))
print(longest_suffix_prefix_kmp("abcababcab"))
print(longest_suffix_prefix_kmp("a"))
print(longest_suffix_prefix_kmp(""))
print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string and an integer K,
# count the total number of possible contiguous substrings of length exactly K.
#
# Input:
# s = "abcdef"
# K = 3
#
# Output: 4
# --------------------------------------------------------------------------------------------
# Mathematical 
# First one will be first 3 letter.., rest letter (6-3) will have another options
# => Total Options = (6-3) + 1
s = 'abcdef'
def possible_substring(s, k):
    if k <= 0 or k > len(s):
        return 0
    total_options = (len(s) - k) + 1
    return total_options
print(possible_substring(s,3))
print(possible_substring(s,8))
print(possible_substring(s,-4))

# ---------------------------------------------------------------------
# BruteForce
def possible_substring(s, k):
    if k <= 0 or k > len(s):
        return 0

    count = 0
    for i in range(len(s)-k+1):
        substring = s[i:i+k]
        count += 1
    return count
print(possible_substring(s,3))
print(possible_substring(s,8))
print(possible_substring(s,-4))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an array of positive integers,
# count the number of pairs of elements at different indices
# whose sum is a power of two.
#
# Input:
# [1, 1, 2, 3, 5]
#
# Output: 4 (0, 1), (0, 3), (1, 3), (3, 4)
# --------------------------------------------------------------------------------------------
# What it means power of two means --
# 1 + 1 = 2     # 2^1 ✅
# 1 + 3 = 4     # 2^2 ✅
# 3 + 5 = 8     # 2^3 ✅
# 7 + 9 = 16    # 2^4 ✅

def pair_find(arr):
    count = 0
    pairs = []
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            sum_two = arr[i] + arr[j]
            if sum_two > 0 and (sum_two & (sum_two - 1)) == 0:
                count += 1
                pairs.append((i,j))
    return pairs, count
print(pair_find([1, 1, 2, 3, 5]))

# ! How to find the total is power of two or, not?
# -----------------------------------------------------------------------------------------
# * Concept : Checking Power of Two in O(1) using Brian Kernighan's Bit Trick
# -----------------------------------------------------------------------------------------
# Syntax : n>0 and (n & n-1) == 0 ------> Condition for to be Power of two
# 1. Core Binary Observation:
#    - In base-2 (binary), every power of two has EXACTLY ONE '1' bit:
#        2^0 = 1  -> 0001
#        2^1 = 2  -> 0010
#        2^2 = 4  -> 0100
#        2^3 = 8  -> 1000
#        2^4 = 16 -> 10000
#    - Any positive integer that is NOT a power of two contains two or more '1' bits
#      (e.g., 6 -> 0110, 10 -> 1010).
#
# 2. The Trick: `n & (n - 1)` (Brian Kernighan's Algorithm):
#    - Subtracting 1 (`n - 1`) always flips the RIGHTMOST '1' bit of `n` to '0', and turns
#      all trailing '0's after it into '1's. All bits to the left remain untouched.
#    - Performing Bitwise AND (`&`) between `n` and `n - 1` therefore erases ONLY the
#      lowest set '1' bit of `n`.
#    - If `n` had only ONE '1' bit to begin with, erasing it leaves `0`.
#
#       Dry Run A: Power of Two (n = 8)
#           n     = 1000  (8)
#           n - 1 = 0111  (7)
#           ----------------
#           &     = 0000  (0)  -> Only one '1' bit existed -> True
#
#       Dry Run B: Not a Power of Two (n = 6)
#           n     = 0110  (6)
#           n - 1 = 0101  (5)
#           ----------------
#           &     = 0100  (4)  -> Higher '1' bit survived -> False
#
# 3. Why `n > 0` is Mandatory:
#    - For n = 0: `0 & (0 - 1)` evaluates to `0 & -1 = 0`, causing a false positive!
#    - For n < 0: Negative numbers are never powers of two (2^x is always > 0).
#    - In two's complement, the most negative number (-2^31) also has a single '1' bit,
#      so `n > 0` blocks both zero and negative edge cases safely.
#
# 4. Complexity:
#    - Time Complexity : O(1) — Single bitwise AND and comparison (no loops or divisions).
#    - Space Complexity: O(1) — Constant memory.
# -----------------------------------------------------------------------------------------

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Method 1 done by me)
# Problem: Given an array and an integer K,
# find the length of the longest contiguous subarray
# in which the difference between the maximum and minimum elements is at most K.
#
# arr = [8, 2, 4, 7]
# K = 4
#
# Output:
# --------------------------------------------------------------------------------------------
# Now for the track of maximum and minimum we can also first create array then get max,min
# But i will get it in during process for less complexity
def longest_subarray(arr, k):
    left = 0
    max_len = 0

    for right in range(len(arr)):
        max_ele = max(arr[left:right+1])
        min_ele = min(arr[left:right+1])

        while max_ele - min_ele > k:
            left += 1
            max_ele = max(arr[left:right+1])
            min_ele = min(arr[left:right+1])

        max_len = max(max_len, right - left + 1)

    return max_len
print(longest_subarray([8, 2, 4, 7], 4))
print(longest_subarray([7], 0))
print(longest_subarray([10, 1, 2, 4, 7, 2], 5))

# -------------------------------------------------------
# Method 2 :
def longest_subarray_bruteforce(arr,k):
    n = len(arr)
    max_len = 0

    for i in range(n):
        current_min = arr[i]
        current_max = arr[i]
        for j in range(i,n):
            current_min = min(current_min, arr[j])
            current_max = max(current_max, arr[j])

            if current_max - current_min <= k:
                max_len = max(max_len, j-i+1)
            else:
                break           # Why the break needed? - if > k then no need to check ahead
    return max_len
print(longest_subarray_bruteforce([8, 2, 4, 7], 4))
print(longest_subarray_bruteforce([7], 0))
print(longest_subarray_bruteforce([10, 1, 2, 4, 7, 2], 5))

# METHOD 1: Sliding Window + Recalculating Min/Max
# Logic: Expand the window, track maximum and minimum, and
# shrink from the left when their difference exceeds K.
# Recalculate min and max after shrinking.
# Time: O(n²) | Space: O(1)

# METHOD 2: Brute Force (Nested Loops)
# Logic: Generate every possible subarray while maintaining
# its minimum and maximum. Stop when max - min exceeds K.
# Time: O(n²) | Space: O(1)

print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array, count how many elements are strictly greater than every element appearing before them.
# The first element is always counted.
#
# Input:
# [3, 5, 2, 8, 6, 10]
#
# Output: 4 (3,5,8,10)
# --------------------------------------------------------------------------------------------
def appearing_element(arr):
    output = [arr[0]]           # It will by default added
    for i in range(1, len(arr)):
        if max(arr[:i]) < arr[i]:
            output.append(arr[i])
    return len(output)
print(appearing_element([3, 5, 2, 8, 6, 10]))       # 4
print(appearing_element([3, 5, 5, 8]))              # 3
# ! Issue : Got problem in Duplicate elements
# Solved...
# ! Problem : Slicing and calling max is too much complexity

# -------------------------------------------------------------------
# Method 2 :
def appearing_element(arr):
    output = [arr[0]]
    max_ele = arr[0]
    for i in range(1,len(arr)):
        if arr[i] == max_ele:
            continue
        elif arr[i] > max_ele:
            max_ele = arr[i]
            output.append(arr[i])
    return len(output)
print(appearing_element([3, 5, 2, 8, 6, 10]))       # 4
print(appearing_element([3, 5, 5, 8]))              # 3

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a string, find the length of the longest contiguous substring
# that does not contain any repeated character.
#
# Input:
# "abcabcbb"
#
# Output:
# "abc"
# --------------------------------------------------------------------------------------------
def longest_substring(s):
    left = 0
    max_len = 0

    substring = ""
    for right in s:
        substring += right
        while left <= len(s) and s[left] in substring[1:]:
            substring = substring[1:]
            left += 1

    # Problem : Getting out the last occurances
    for right_num in substring[::-1]:
        if right_num in substring[:-1]:
            substring = substring[:-1]
        else:
            break
  

    return len(substring)
print(longest_substring("abcabcbb"), "Wrong")  # 3 ("abc")
print(longest_substring("pwwkew"), "Wrong")    # 3 ("wke")
print(longest_substring("abcdefaa"), "Wrong")  # 6 ("abcdef")
# ! Wrong : 
# What if repetation happens in between....here we can't apply 'Variable Sliding Window' Rule ❌❌

# -----------------------------------------------------------------
# We will add the new letter untill it's not present in current substring
def longest_substring(s):
    seen = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        # Shrink from the left untill the incoming character is no longer duplicate
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len, right-left+1)
    return max_len
print(longest_substring("abcabcbb"))  # 3 ("abc")
print(longest_substring("pwwkew"))    # 3 ("wke")
print(longest_substring("abcdefaa"))  # 6 ("abcdef")