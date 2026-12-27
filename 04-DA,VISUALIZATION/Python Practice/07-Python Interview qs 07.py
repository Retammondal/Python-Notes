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

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI(Very nice question revised prefix Sum + BitXOR + Left shift operator)
# Problem: Given a string containing lowercase English letters,
# find the length of the longest substring in which every vowel (a, e, i, o, u)
# appears an even number of times.
#
# Input: "eleetminicoworoep"
# --------------------------------------------------------------------------------------------
# ❌❌ Use Sliding Window
def vowel(s):
    vowels = "aeiou"
    left = 0
    max_len = 0
    for right in range(len(s)):
        count = 0
        if s[right] in vowels:
            count += 1
        while count % 2 != 0:
            if s[left] in vowels:
                count -= 1
            left += 1
        max_len = max(max_len, right-left)
    return max_len
print(vowel("eleetminicoworoep"), "Wrong")

# ========================================================================
# Why Sliding Window Doesn't Work Here
#
# Sliding window works when an invalid window can be fixed
# by shrinking it from the left.
# Here, vowel counts must be even, but parity can change.
# Example:
# - First 'e'  -> Odd count (invalid)
# - Second 'e' -> Even count (valid)
#
# So, an invalid window can become valid by expanding right.
# Shrinking early may remove characters needed for a longer valid substring.
#
# Conclusion:
# Standard sliding window is not suitable because parity
# is not monotonic (invalid can become valid again).
#
# Better approach: Prefix XOR + Bitmask.
# ========================================================================

# ✅ Correct Method :
# We dont need freq count of every vowel
# * Bitmask XOR Concept : Whenever we will be said even no. of occurance we can think of it
# a --> 0,2,4,6,... counts will be taken ; We can take help of Bit XOR
# a = 1 (Let say); 
#       1 occurance --> 1
#       2 occurance --> 1^1 = 0
#       3 occurance --> 1^1^1 = 1
#       4 occurance --> 1^1^1^1 = 0
# Let say we take a = 1; b = 2
#       All a & b has even occurance --> 1^1^...^2^2^.. = 0
#       Any one has odd occurance    --> 1^1^1^...^2^2^.. = 1
# * Mask + Prefix
# 1. Start with mask = 0.
# 2. Traverse the string.
# 3. If the character is a vowel, flip its corresponding bit using XOR.
# 4. Check whether this mask already exists in the Map.
# 5. If yes, calculate the substring length.
# 6. If no, store its first occurrence.

def evenCountVowels(s):
    vowels_bit = {
        'a' : 0,
        'e' : 1,
        'i' : 2,
        'o' : 3,
        'u' : 4
    }
    first_seen_mask = {0:-1}
    curr_mask = 0
    max_len = 0
    for i,ch in enumerate(s):
        if ch in vowels_bit:
            curr_mask ^= (1 << vowels_bit[ch])
        if curr_mask in first_seen_mask:
            max_len = max(max_len, i - first_seen_mask[curr_mask])
        else:
            first_seen_mask[curr_mask] = i
    return max_len
print(evenCountVowels("eleetminicoworoep"))

# ========================================================================
# * (1 << vowels_bit[ch]) - Left Shift Operator
#
# 1. vowels_bit[ch] gives the bit position of the vowel.
# 2. (1 << n) shifts binary 1 to the left by n positions.
# 3. It creates a number with only the nth bit set to 1.
#
# Example:
# vowels_bit = {'a': 0, 'e': 1, 'i': 2, 'o': 3, 'u': 4}
#
# 1 << 0  -> 00001  (a)
# 1 << 1  -> 00010  (e)
# 1 << 2  -> 00100  (i)
# 1 << 3  -> 01000  (o)
# 1 << 4  -> 10000  (u)
#
# mask ^= (1 << vowels_bit[ch])
# Toggles that vowel's bit: 0 -> 1 or 1 -> 0.
#
# 0 = Even count
# 1 = Odd count
# ========================================================================


print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: A balanced string contains an equal number of L and R characters.
# Given a balanced string, split it into the maximum number of balanced substrings.
#
# Input: "RLRRLLRLRL" --> RL ; RRLL ; RL ; RL
# --------------------------------------------------------------------------------------------
def max_balanced_substring(s):
    balance = 0
    count = 0

    for ch in s:
        if ch == "R":
            balance += 1
        else:
            balance -= 1
        
        if balance == 0:            # Balance will only be 0 when both same count came..
            count += 1
    return count
print(max_balanced_substring("RLRRLLRLRL"))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Ques not too hard but learnt Counter Substraction ; Counter.keys(); Union of Keys)
# Problem: Given two strings, determine whether they are almost equivalent.
#
# Two strings are almost equivalent
# if the difference between the frequency of every character in the two strings is at most 3.
#
# Input:
# word1 = "aaaa"
# word2 = "bccb"
#
# Output:
# --------------------------------------------------------------------------------------------
def equivalent(s1,s2):
    s1_count = Counter(s1)
    s2_count = Counter(s2)
    # print(s1_count, s2_count)
    diff = {                                                        # {'b': 2, 'a': 4, 'c': 2}
        char : abs(s1_count[char] - s2_count[char])
        for char in s1_count.keys() | s2_count.keys()
    }
    
    if all(value <= 3 for value in diff.values()):
        return True
    else:
        return False
print(equivalent('aaaa', 'bccb'))

# =======================================================================
# * 1. UNION OF KEYS (|)
# Combines all unique keys from both Counters.
# Duplicate keys appear only once.
# * .keys() returns a dict_keys object, not a list. --> We can iterate through it though
# Method 1: Union of dictionary keys
# s1_count.keys() | s2_count.keys()

# Method 2: Using set() with concatenation
# set(list(s1_count.keys()) + list(s2_count.keys()))


# * 2. COUNTER SUBTRACTION (-)
# Subtracts s2 frequencies from s1 frequencies.
# Keeps only positive differences.
# Zero and negative differences are removed.
# This does NOT include extra characters from s2.
# =======================================================================

# ---------------------------------------------------------
# Method 2 :
def equivalent(s1,s2):
    s1_count = Counter(s1)
    s2_count = Counter(s2)

    for ch in set(s1 + s2):
        count1 = s1_count.get(ch, 0)
        count2 = s2_count.get(ch, 0)

        if abs(count1 - count2) > 3:
            return False
    return True

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: A special character is an English letter that appears in both lowercase and uppercase forms in a string.
# Count how many different letters satisfy this condition.
#
# Input: "aaAbcBC"
# output: 3
# --------------------------------------------------------------------------------------------
def check(s):
    lowercase = set()
    uppercase = set()
    for ch in s:
        if ch.islower():
            lowercase.add(ch)
        elif ch.isupper():
            uppercase.add(ch)

    count = 0
    for ch in lowercase:
        if ch.upper() in uppercase:
            count += 1
    return count
print(check('aaAbcBC'))
        
print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing asterisks (*) and vertical bars (|), 
# count the asterisks that are outside pairs of vertical bars.
# Characters between each pair of vertical bars should be ignored.
#
# Input: "l|*e*et|c**o|*de|"
# Output: 2
# --------------------------------------------------------------------------------------------
def count_aster(s):
    bar = 0
    count = 0
    for ch in s:
        if ch == "|" and bar == 0:
            bar += 1
        elif ch == "|" and bar == 1:
            bar -= 1
        
        if bar == 0 and ch == "*":
            count += 1
    return count
print(count_aster("l|*e*et|c**o|*de|"))

# ------------------------------------------------
# Method 2 :
def count_aster(s):
    inside = False
    count = 0
    for ch in s:
        if ch == "|":
            inside = not inside
        elif ch == "*" and not inside:
            count += 1
    return count
print(count_aster("l|*e*et|c**o|*de|"))

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing letters and non-letter characters
# (such as special characters, digits, or spaces), reverse each contiguous
# group of letters independently while keeping all non-letter characters
# at their original positions.
#
# Example 1:
# Input: "ab-cd"
# Output: "ba-dc"
# --------------------------------------------------------------------------------------------
def reverse(s):
    ans = []
    curr_list = []
    for ch in s:
        if ch.isalpha():
            curr_list.append(ch)
        else:
            ans.extend([*curr_list[::-1], ch])              # * Just like ... in javascript
            curr_list = []
    ans.extend(curr_list[::-1])
    return "".join(ans)
print(reverse("ab-cd"))          # ba-dc
print(reverse("a-bC-dEf-ghIj"))  # a-Cb-fEd-jIhg
print(reverse("ab12cd!"))        # ba12dc!

print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing English letters and special characters,
# reverse only the English letters while keeping all special characters at their original positions.
#
# Input: "ab-cd"
# --------------------------------------------------------------------------------------------
def reverse(s):
    chars = list(s)
    left = 0
    right = len(chars) - 1

    while left < right:
        if not chars[left].isalpha():
            left += 1
        elif not chars[right].isalpha():
            right -= 1
        else:
            chars[left], chars[right] = chars[right], chars[left]
            left += 1
            right -= 1
    return "".join(chars)
print(reverse("ab-cd"))          # ba-dc
print(reverse("a-bC-dEf-ghIj"))  # a-Cb-fEd-jIhg
print(reverse("ab12cd!"))        # ba12dc!

print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array of positive integers, calculate the absolute difference between:
# - The sum of all array elements.
# - The sum of all digits of all array elements.
#
# Input: [1, 15, 6, 3]
# Output:
# --------------------------------------------------------------------------------------------
def abs_diff(nums):
    def digit_sum(num):
        total = 0
        while num:
            total += num % 10 
            num //= 10
        return total
    total = sum(nums)
    digit_total = sum([digit_sum(x) for x in nums])

    return abs(total - digit_total)
print(abs_diff([1, 15, 6, 3]))

print("----------------------16-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given a list of 2D coordinates. Starting from the first point,
# calculate the minimum time required to visit all points in the given order.
#
# You can move:
# - Horizontally by one unit per second.
# - Vertically by one unit per second.
# - Diagonally by one unit per second.
#
# Input:
# points = [[1, 1], [3, 4], [-1, 0]]
#
# Output:
# --------------------------------------------------------------------------------------------
def time_required(points):
    current = points[0]
    total_time = 0

    for x, y in points[1:]:
        dx = abs(x - current[0])
        dy = abs(y - current[1])

        while dx != dy:
            if dx > dy:
                dx -= 1
            else:
                dy -= 1
            total_time += 1

        total_time += dx
        current = [x, y]
    return total_time
print(time_required([[1, 1], [3, 4], [-1, 0]]))

# ----------------------------------------------------
# Method 2 :
# HINT :
# Think about diagonal movement first.
# You can move diagonally, horizontally, or vertically in 1 second per step.
# Consider moving from (1, 1) to (3, 4).
# Difference in x: abs(3 - 1) = 2
# Difference in y: abs(4 - 1) = 3
# Instead of calculating diagonal and remaining moves separately, you can use:
# time = max(dx, dy)
# Why? Because diagonal movement covers both directions simultaneously.

def time_required(points):
    total_time = 0
    for i in range(1,len(points)):
        x1,y1 = points[i-1]
        x2,y2 = points[i]

        dx = abs(x2 - x1)
        dy = abs(y2 - y1)

        total_time += max(dx,dy)
    return total_time
print(time_required([[1, 1], [3, 4], [-1, 0]]))

print("----------------------17-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Bruteforce i can do...but learnt effecient way)
# Problem: Given a strictly increasing array and an integer diff, count the
# number of triplets (i, j, k) satisfying:
#
# i < j < k
# nums[j] - nums[i] = diff
# nums[k] - nums[j] = diff
#
# Input:
# nums = [0, 1, 4, 6, 7, 10]
# diff = 3
#
# Output: 2
# --------------------------------------------------------------------------------------------

# Method 1 : BruteForce Method
# # loops --> loop inside loop

# * Method 2 :
# Rather than looping as they are strictly increasing we can directly check if num+diff present or not
def triplets(nums, diff):
    values = set(nums)
    count = 0

    for num in nums:
        if num + diff in values and num + 2*diff in values:
            count += 1
    return count
print(triplets([0, 1, 4, 6, 7, 10], 3))

print("----------------------18-----------------------")
# --------------------------------------------------------------------------------------------
# * Problem identified by me..just take some little mathematical help
# Problem: Given an array of integers, you can remove either:
# - Exactly two equal elements in one operation.
# - Exactly three equal elements in one operation.
# Find the minimum number of operations required to empty the array. If it is impossible, return -1.
#
# Input: [2, 3, 3, 2, 2, 4, 2, 3, 4]
# Output:
# --------------------------------------------------------------------------------------------
# 2 equal -- 1
# 4 equal -- 2
# 5 equal -- 2
# 6 equal -- 2
# Problem : use groups of 3 as much as possible, but avoid leaving 1 element behind.
# * SOlution : freq % 3
# Remainder 0: Use only groups of 3.
# Remainder 1: Replace one group of 3 plus the leftover 1 with two groups of 2.
# Remainder 2: Add one group of 2.

def remove(nums):
    frequency = Counter(nums)
    operations = 0
    for freq in frequency.values():
        if freq == 1:
            return -1

        remainder = freq % 3
        if remainder == 0:
            operations += freq // 3
        else:                       # Case of Remainder = 1 and 2
            operations += freq // 3 + 1
    return operations
        
print(remove([2, 3, 3, 2, 2, 4, 2, 3, 4]))

print("----------------------19-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a string, determine whether it can become a palindrome by deleting at most one character.
# Input: "abca"
# Output:True
# --------------------------------------------------------------------------------------------
# * Hint :
# Start with left = 0 and right = len(s) - 1.
# If s[left] == s[right], move both pointers inward.
# If they don't match, you have two choices:
# Skip the left character.
# Skip the right character.
# If either remaining substring is a palindrome, return True.

def isPalindromeRemove(s):
    def isPalindrome(s):
        left = 0
        right = len(s)-1
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
    
    left = 0
    right = len(s)-1
    while left < right:
        if s[left] != s[right]:
            return (
                isPalindrome(s[left+1:right+1]) or
                isPalindrome(s[left:right])
            )
        left += 1
        right -= 1
    return True
print(isPalindromeRemove("abca"))
print(isPalindromeRemove("abcaa"))