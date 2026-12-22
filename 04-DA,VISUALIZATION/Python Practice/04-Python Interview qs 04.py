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
def same_sum(nums):
    target = sum(nums)
    curr_sum = 0
    pref_sum_count = {0:1}
    count = 0
    for num in nums:
        curr_sum += num
        prev_sum = curr_sum - target
        count += pref_sum_count.get(prev_sum,0)
        pref_sum_count[curr_sum] = pref_sum_count.get(curr_sum, 0) + 1
    return count
print(same_sum([10, 4, -8, 7]))
print(same_sum([3, -3, 3]))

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

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: A DNA sequence consists of characters A, C, G, and T.
# Given a DNA string, find all 10-character-long sequences that occur more than once.
#
# Input:
s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
#
# Output:
# --------------------------------------------------------------------------------------------
# Hint : Use Sliding Window
# Occur more than once we no need to store it's count
def longest_sequence(s):
    seen = set()
    result = set()              # Why set? - if result comes > 2 then it will cancels out
    for i in range(len(s)-10+1):
        sub_sequence = s[i:i+10]
        if sub_sequence in seen:
            result.add(sub_sequence)
        else:
            seen.add(sub_sequence)
    return list(result)

print(longest_sequence(s))

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Easy Question but learnt Counter <= comparison ; all; freq.items())
# Problem: You are given:
# - A list of words.
# - A string called chars.
# A word can be formed if all its characters are available in chars, considering character frequencies.
#
# Return the sum of the lengths of all words that can be formed.
#
# Input:
# words = ["cat", "bt", "hat", "tree"]
# chars = "atach"
#
# Output: 6
# --------------------------------------------------------------------------------------------
# Method 1
def word_length(words,chars):
    chars_freq = Counter(chars)
    result = ""
    for word in words:
        word_freq = Counter(word)
        if word_freq <= chars_freq:
            result += word
    return len(result)
print(word_length(["cat", "bt", "hat", "tree"], "atach"))

# * Problem : 
# Python version: Comparing Counter objects with <= (multiset inclusion) was added in Python 3.10. 
# On Python 3.9 or earlier, word_freq <= chars_freq raises a TypeError.
# Method 2 : use all
def word_length(words,chars):
    chars_freq = Counter(chars)
    result = ""
    for word in words:
        word_freq = Counter(word)
        if all(count <= chars_freq[ch] for ch,count in word_freq.items()):
            result += word
    return len(result)
print(word_length(["cat", "bt", "hat", "tree"], "atach"))

# * NOTES:
# word_freq.items() returns character-frequency pairs.
# count <= chars_freq[ch] checks whether enough characters are available.
# all() returns True only if every condition is True.

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two sentences, return all words that appear exactly once in both sentences.
#
# Input:
s1 = "this apple is sweet boy"
s2 = "this apple is sour boy cute"
#
# Output:
# --------------------------------------------------------------------------------------------
def one_word(s1,s2):
    s1 = s1.split()
    s2 = s2.split()
    if len(s2)>len(s1):
        s1,s2 = s2,s1
    s1_freq = Counter(s1)
    s2_freq = Counter(s2)
    result = []
    for ch,count in s1_freq.items():
        if ch in s2_freq and count == 1 and count == s2_freq[ch]:
            result.append(ch)
    return result
    
print(one_word(s1,s2))

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two sentences, return all words that appear exactly once accross both sentences.
#
# Input:
s1 = "this apple is sweet boy"
s2 = "this apple is sour boy cute"
#
# Output:
# --------------------------------------------------------------------------------------------
def uncommon_from_sentence(s1,s2):
    words = s1.split() + s2.split()
    freq = Counter(words)
    result = [word for word,count in freq.items() if count == 1]
    return result
print(uncommon_from_sentence(s1,s2))
    
print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Learnt freq.most_common() & re.findall())
# Problem: Given a paragraph and a list of banned words,
# return the most frequently occurring word that is not banned.
# The paragraph may contain punctuation and uppercase letters.
#
# Input:
# paragraph = "Bob hit a ball, the hit BALL flew far after it was hit."
#
# banned = ["hit"]
# Output: "ball"
# --------------------------------------------------------------------------------------------
import re
def most_common_word(paragraph, banned):
    words = re.findall(r"[a-z]+",paragraph.lower())
    banned_words = set(banned)              # b/c multiple banned words can be
    valid_words = [word for word in words if word not in banned_words]
    freq = Counter(valid_words)
    return freq.most_common(1)[0][0]
print(most_common_word("Bob hit a ball, the hit BALL flew far after it was hit.", ["hit"]))

# * NOTE :
# frequency.most_common()     # All elements sorted by frequency in array
# frequency.most_common(1)    # Top 1 in array
# frequency.most_common(3)    # Top 3 in array

# frequency.most_common(1)[0]     # ('apple', 3)
# frequency.most_common(1)[0][0]  # 'apple'
# frequency.most_common(1)[0][1]  # 3

# * NOTE :
# re.findall() finds all non-overlapping matches of a regex pattern in a string and returns them as a list

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI (Leanrt Python Counter Intersection; Counter.elements(); Nested List Comprehension)
# Problem: Given an array of strings, return all characters that appear in every string.
# If a character appears multiple times in every string, include it that many times in the answer.
#
# Input:
# words = ["bella", "label", "roller"]
#
# Output: ['e','l','l']
# --------------------------------------------------------------------------------------------
# * Method 1 :
def chr_repeat(words):
    if not words:
        return 
    initial_word = words[0]
    initial_word_counter = Counter(initial_word)
    result = []
    for word in words[1:]:
        word_counter = Counter(word)
        for ch,count in initial_word_counter.items():
            initial_word_counter[ch] = min(initial_word_counter.get(ch,0),word_counter.get(ch,0))       
    result = [ch for ch,count in initial_word_counter.items() for _ in range(count)]                # * Nested List Comprehension
    return result
print(chr_repeat(["bella", "label", "roller"]))

# * Nested List Comprehension
# Syntax: [expression for item in iterable for subitem in sub_iterable]
# Loops execute from left to right, just like regular nested loops.

# --------------------------------------------------------------
# * Method 2 :
def chr_repeat(words):
    if not words:
        return 
    initial_word = words[0]
    common = Counter(initial_word)
    for word in words[1:]:
        common = common & Counter(word)                 # Also can be written as:
                                                        # common &= Counter(word)
    return list(common.elements())
print(chr_repeat(["bella", "label", "roller"]))

# * Python Counter Speciality:
# 1. Counter Intersection (&)
#    Keeps only common keys with their minimum counts.
# 2. Counter.elements()
#    Returns an iterator containing each key repeated by its count.
#    Ignores keys with counts <= 0.

# Key Points:
# &                  -> Intersection (minimum frequency)
# common.elements()  -> Iterator of repeated elements
# list()             -> Converts iterator into a list

print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string representing a license key and an integer k, reformat the string so that:
# - All letters are uppercase.
# - Groups contain exactly k characters, except the first group.
# - Groups are separated by hyphens.
# - Existing hyphens are removed.
#
# Input:
# s = "5F3Z-2e-9-w"
# k = 4
#
# Output:
# --------------------------------------------------------------------------------------------
# Remove - 
# Convert lowercase to uppercase
# Divide chr into group of k separated by - except the first group(that can be of any length)
# May be we can't spread all in k character...so rest will be included in first group

def string_format(s,k):
    cleaned = s.replace("-","").upper()
    result = []
    first_group_len = len(cleaned) % k                # What is this?
                                                # Whatever will be left will be given to first group
    if first_group_len > 0:
        result.append(cleaned[:first_group_len])
    for i in range(first_group_len, len(cleaned), k):
        result.append(cleaned[i:i+k])
    
    return "-".join(result)
print(string_format("5F3Z-2e-9-we5t", 4))
print(string_format("5F3Z-2e-9-w", 2))

# Method 2 :
# I have to came from right to left ; so that rest gropus came in first spliting
def string_format(s,k):
    cleaned = s.replace("-","").upper()
    result = []
    i = len(cleaned)-1
    while i >= k:
        result.append(cleaned[i-k+1:i+1])
        i -= k
    result.append(cleaned[:i+1])
    result.reverse()
    return "-".join(result)
print(string_format("5F3Z-2e-9-we5t", 4))
print(string_format("5F3Z-2e-9-w", 2))

print("----------------------16-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two non-negative integers represented as strings, return their sum as a string.
# You cannot convert the complete strings into integers directly.
#
# Input:
# num1 = "11"
# num2 = "123"
#
# Output: "134"
# --------------------------------------------------------------------------------------------
# Hint :
# Start with two pointers at the last index of each string.
# Extract one digit from each string and convert only those digits to integers.

def add_two_integer(s1,s2):
    i = len(s1)-1
    j = len(s2)-1
    carry = 0
    result = []

    while i >= 0 and j >= 0:
        num1 = int(s1[i])
        num2 = int(s2[j])
        curr_sum = num1 + num2 + carry
        carry = curr_sum // 10
        result.append(str(curr_sum % 10))
        # print(num1,num2, curr_sum)
        i -= 1
        j -= 1
    
    if i < j:               # Taking so that everytime i is greater
        i,j = j,i
        s1,s2 = s2,s1

    while i >= 0:
        curr_sum = int(s1[i]) + carry
        carry = curr_sum // 10
        result.append(str(curr_sum % 10))
        i-=1

    if carry:                               # IF carry left over then has to add
        result.append(str(carry))

    return "".join(result[::-1])

print(add_two_integer("19", "123"))
print(add_two_integer("12", "34"))    # "46"
print(add_two_integer("19", "1234"))  # "1253"
# print(112 % 10)                  # Give last one
# print(112 // 10)                 # Give first all except last one


# -------------------------------------------------------------
# Method 2 :
def add_two_integer(s1,s2):
    i = len(s1)-1
    j = len(s2)-1
    carry = 0
    result = []

    while i >= 0 or j >= 0 or carry:
        num1 = int(s1[i]) if i >= 0 else 0              # Why is this..if i ends up then it will given 0
        num2 = int(s2[j]) if j >= 0 else 0

        curr_sum = num1 + num2 + carry
        carry = curr_sum // 10
        result.append(str(curr_sum % 10))

        i -= 1
        j -= 1
    return "".join(result[::-1])
print(add_two_integer("19", "123"))
print(add_two_integer("12", "34"))    # "46"
print(add_two_integer("19", "1234"))  # "1253"

print("----------------------17-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given two strings of equal length.
# You can choose exactly two positions in one string and swap their characters.
# Determine whether the two strings can become equal after at most one such swap.
#
# Input:
# s1 = "bank"
# s2 = "kanb"
#
# Output: True
# --------------------------------------------------------------------------------------------
# If get position of each chr and check if two characters only has separate position..Done
def one_swap(s1,s2):
    if len(s1) != len(s2):
        return False
    
    differences = []
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            differences.append(i)

    if len(differences) == 0:
        return True
    if len(differences) != 2:
        return False

    p,q = differences
    return (
        s1[p] == s2[q] and s1[q] == s2[p]
    )
print(one_swap("bank", "kanb"))
print(one_swap("attack", "defenc"))

print("----------------------18-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Sometimes when typing a name, a character may be pressed for a longer time and appear multiple times.
#
# Given two strings:
# - name: The original intended name.
# - typed: The actual typed string.
# Determine whether typed could have been produced by long-pressing some characters in name.
#
# Input:
# name = "alex"; 'saeed'
# typed = "aaleex"; 'ssaaedd'
#
# Output:
# --------------------------------------------------------------------------------------------
def type_mistake(name,typed):
    i = 0
    j = 0
    while j < len(typed):
        if i < len(name) and name[i] == typed[j]:
            i += 1
            j += 1
        elif j > 0 and typed[j] == typed[j-1]:
            j += 1
        else:
            return False
    return i == len(name)
print(type_mistake("alex", 'aaleex'))
print(type_mistake("saeed", 'ssaaedd'))