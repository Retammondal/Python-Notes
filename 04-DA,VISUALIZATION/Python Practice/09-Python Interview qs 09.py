print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string, find the maximum length of a substring located between two equal characters.
# The two equal characters themselves are not included in the length.
# If no such pair exists, return -1.
#
# Input:
# s = "abca"
#
# Output: 2
# --------------------------------------------------------------------------------------------
# If i can find out the positions of each characters
# Confusion : In b/w the character can be present..
def find(s):
    first_position = {}
    max_len = -1
    for i,ch in enumerate(s):
        if ch in first_position:
            length = i - first_position[ch] - 1
            max_len = max(max_len, length)
        else:
            first_position[ch] = i
    return max_len
print(find("abca"))
print(find("abcabchsa"))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(All about thinking Process ; code is not hard)
# Problem: A deci-binary number is a positive integer containing only digits 0 and 1.
# Given a string representing a positive integer n,
# find the minimum number of deci-binary numbers needed to add up to n.
#
# Input:
# n = "32"
# --------------------------------------------------------------------------------------------
# You need to return the minimum count of deci-binary numbers whose sum equals n.
# 32 --> 10+10+12 --> 3 counts
# *💡 Hint: Look carefully at the largest digit in "32". 
# Think about why you need at least 3 numbers to create the digit 3 using only 0 and 1.
def minPartition(n):
    max_digit = 0
    for ch in n:
        digit = int(ch)
        max_digit = max(max_digit, digit)
    return max_digit
print(minPartition("32"))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Know Counter.update())
# Problem: You are given an array of strings.
# You can rearrange the characters within the strings.
# Determine whether it is possible to make all strings equal.
#
# Input:
# words = ["abc", "aabc", "bc"]
#
# Output:
# True
# --------------------------------------------------------------------------------------------
# * CONCEPT: 
# Counter().update() adds frequencies to an existing Counter, rather than replacing them.

from collections import Counter
def makeEqual(words):
    total_freq = Counter()
    for word in words:
        total_freq.update(word)
    n = len(words)
    for count in total_freq.values():
        if count % n != 0:
            return False
    return True
print(makeEqual(['abc','aabc','bc']))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a lowercase string s and an integer k:
# 1. Convert every character into its alphabet position (a = 1, b = 2, ..., z = 26).
# 2. Join all the resulting numbers into a string.
# 3. Perform the digit-sum transformation k times.
# Return the final integer.
#
# Input:
# s = "iiii"
# k = 1
#
# Output:
# --------------------------------------------------------------------------------------------
# * Digit-sum transformation 3 times means : 9875 --> 9+8+7+5 = 29 --> 2+9 = 11 --> 1+1=2
import string
def operation(s,k):
    letters = string.ascii_lowercase
    letter_num = {}
    for i,ch in enumerate(letters):
        letter_num[ch] = i+1

    curr_string = ""
    for ch in s:
        curr_string += str(letter_num[ch])
    
    curr_total = 0
    for _ in range(k):
        inner_total = 0
        for ch in curr_string:
            inner_total += int(ch)
        curr_string = str(inner_total)
        curr_total = inner_total
        if inner_total < 10:
            break
    return curr_total
print(operation("iiii",1))
print(operation("iiii",2))
print(operation("iiii",3))

# -----------------------------------------------------------
# Method 2 :
def operation(s,k):
    converted = ""
    for ch in s:
        position = ord(ch) - ord("a") + 1
        converted += str(position)
    
    curr_string = converted
    for _ in range(k):
        inner_total = 0
        for digit in curr_string:
            inner_total += int(digit)
        curr_string = str(inner_total)
        if inner_total < 10:
            break
    return int(curr_string)
print(operation("iiii",1))
print(operation("iiii",2))
print(operation("iiii",3))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string s, divide it into groups of size k.
# If the final group contains fewer than k characters, fill it with the given character fill.
# Return the resulting list of groups.
#
# Input:
# s = "abcdefghi"
#
# k = 3
# fill = "x"
#
# Output:
# --------------------------------------------------------------------------------------------
# Splitting in k groups --> 9 % 3 = 0 --> perfectly divisable
def split(s,k,fill):
    result = []
    for i in range(0,len(s),k):
        group = s[i:i+k]
        if len(group) < k:
            group += fill * (k - len(group))
        result.append(group)
    return result
print(split("abcdefghi", 3, "x"))  # Output: ['abc', 'def', 'ghi']
print(split("abcdefghi", 4, "x"))  # Output: ['abcd', 'efgh', 'ixxx']
print(split("abcdefghi", 6, "-"))  # Output: ['abcd', 'efgh', 'i---']

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Learnt bisect_right() and accumulate)
# Problem: You are given an array nums and an array of queries.
#
# For each query, find the maximum number of elements you can select
# from nums such that their sum is less than or equal to the query.
# You can select any elements, not necessarily consecutive ones.
#
# Input:
# nums = [4, 5, 2, 1]
# queries = [3, 10, 21]
#
# Output: [2,3,4]
# --------------------------------------------------------------------------------------------
# Method 1 :
def operation_sindoor(queries,nums):
    sorted_nums = sorted(nums)

    def max_elements(query):
        total = 0
        count = 0
        for num in sorted_nums:
            total += num
            if total > query:
                return count
            count += 1
        return count
    result = [max_elements(query) for query in queries]
    return result

print(operation_sindoor([3, 10, 21], [4, 5, 2, 1]))

# -----------------------------------------------------------
# * Method 2 :
# bisect_right() finds the insertion index for an element in a sorted list.
# If the element already exists, it returns the position after the rightmost occurrence
# 'accumulate' makes sum for each nums cummulatively

from itertools import accumulate
from bisect import bisect_right
def operation_sindoor_fast(queries, nums):
    sorted_nums = sorted(nums)
    prefix_sum = list(accumulate(sorted_nums))
    
    result = []
    for query in queries:
        result.append(bisect_right(prefix_sum, query))
    return result
print(operation_sindoor_fast([3, 10, 21], [4, 5, 2, 1]))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Alice is typing a string but may accidentally hold down a key, causing one character to appear multiple times consecutively.
# Given the final typed string, calculate how many original strings could have produced it if Alice made at most one such mistake.
#
# Input:
# word = "abbcccc"
#
# Output:
# --------------------------------------------------------------------------------------------
# "abbcccc" → No mistake
# "abcccc"  → Extra b typed
# "abbccc" → Extra c typed
# "abbcc" → Extra c typed
# "abbc" → Extra c typed
# Total 5 Mistakes
# If we get no. of consecutive repeating + 1 (for No Mistake count)
def ans(word):
    count = 0
    for i,ch in enumerate(word):
        if ch == word[i-1]:
            count += 1
    count += 1      # No Mitake one
    return count
print(ans('abbcccc'))

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a string containing lowercase English letters,
# find the maximum number of times the word "balloon" can be formed using the available characters.
#
# Each character can be used only once.
#
# Input:
# text = "loonbalxballpoon"
#
# Output:
# --------------------------------------------------------------------------------------------
def formation(text,word):
    freq = Counter(text)
    possible = []
    for ch in set(word):
        required_count = word.count(ch)
        available_count = freq[ch]
        possible.append(available_count // required_count)
    return min(possible)
print(formation("loonbalxballpoon", "balloon"))

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI(Good Quesstion..Brain+logic)
# Problem: You are given an integer array queries and an integer intLength.
# For every query, find the queries[i]-th smallest positive palindrome having exactly intLength digits.
# If no such palindrome exists, return -1.
#
# Input:
# queries = [1, 2, 3, 4, 5]
# intLength = 3
#
# Output: [101, 111, 121, 131, 141]
# --------------------------------------------------------------------------------------------
# A palindrome reads the same forward and backward.
# For example, with intLength = 3: 101; 111; 121; 131; 141
# We only need to determine the first half (including the middle)
# First Half Lenght = (length+1)//2
# First Half = start + (k-1)
# Start = 10 ** (half Lenght - 1)
# - Odd length (3): Mirror the first half, excluding its last digit.
#   - 14 → 141
# - Even length (4): Mirror the entire first half.
#   - 10 → 1001

def kthPalindrome(queries, intLength):
    half_length = (intLength + 1) // 2
    start = 10 ** (half_length - 1)
    end_limit = 10 ** half_length
    result = []

    for query in queries:
        prefix = start + query - 1                  # for 3 : 10+3-1 = 12
        if prefix >= end_limit:
            result.append(-1)
            continue
        
        left = str(prefix)
        if intLength % 2 == 0:
            palindrome = left + left[::-1]
        else:
            palindrome = left + left[:-1][::-1]
        result.append(int(palindrome))
    return result
print(kthPalindrome([1, 2, 3, 4, 5], 3))
print(kthPalindrome([1, 2, 3, 4, 5], 7))

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given an integer array arr and an integer difference,
# find the length of the longest subsequence where the difference between consecutive selected elements is equal to difference.
#
# A subsequence does not need to be contiguous, but the relative order must be maintained.
#
# Input:
# arr = [1, 2, 3, 4]
# difference = 1
#
# Output:
# --------------------------------------------------------------------------------------------
# * Hint :
# Instead of checking every previous element, use a dictionary.
# For every element num, think about:
# What previous value do you need? (num - difference)
# What is the longest subsequence ending at that previous value?
# How can you extend its length by 1?
def check(arr,diff):
    subsequence = {}
    ans = 0

    for num in arr:
        prev = num - diff
        subsequence[num] = subsequence.get(prev, 0) + 1
        ans = max(ans, subsequence[num])
    return ans,subsequence
print(check([1, 2, 3, 4], 1))
print(check([1, 2, 3, 4, 45, 46, 47, 48, 49], 1))       # {1: 1, 2: 2, 3: 3, 4: 4, 45: 1, 46: 2, 47: 3, 48: 4, 49: 5}

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: There are n friends sitting in a circle, numbered from 1 to n.
# Starting from friend 1, count k friends clockwise. The k-th friend is eliminated.
# Continue until only one friend remains.
# Return the winner's number.
#
# Input:
# n = 5
# k = 2
# --------------------------------------------------------------------------------------------
# Circle means for indexing i have to take %
def winner(n,k):
    positions = [i for i in range(1,n+1)]
    index = 0
    while len(positions) > 1:
        index = (index + k - 1 ) % len(positions)
        positions.pop(index)

    return positions[0]
print(winner(5,2))

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two strings s1 and s2 of equal length, determine whether one string can break the other.
#
# A string x can break string y if, after sorting both strings,
# every character in x is greater than or equal to the corresponding character in y.
#
# Input:
# s1 = "abc"
# s2 = "xya"
#
# Output:
# True
# --------------------------------------------------------------------------------------------
def checkIfCanBreak(s1,s2):
    s1 = sorted(s1)
    s2 = sorted(s2)
    first_break = True
    second_break = True

    for i in range(len(s1)):
        if s1[i] < s2[i]:
            first_break = False
        if s2[i] < s1[i]:
            second_break = False
    return first_break or second_break
print(checkIfCanBreak('abc', 'xya'))