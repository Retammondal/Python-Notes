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
# *** VVI (Dynamic Programming)
# Problem: You are given an array cost, where cost[i] represents the cost of stepping on the ith stair.
# You can climb either one or two steps at a time. Find the minimum cost required to reach the top.
#
# Input: [10, 15, 20]
# Output : 15
# --------------------------------------------------------------------------------------------
# We have stairs 0-1-2; we are currently before 0 and need to go after 2
# You can climb 1 or 2 stairs at a time.
# You pay the cost of every stair you land on.
# You can start at stair 0 or stair 1.
# Your goal is to reach the top with the minimum total cost.
# * Key idea: At every position, choose the cheaper of the two possible ways to reach it.
# * So, to calculate the minimum cost to reach stair 4, we only need to know the minimum cost of reaching stair 3 and stair 2.

def min_cost(cost):
    n = len(cost)

    dp = [0] * n                                # dp[i] = minimum cost to reach stair i
    dp[0] = cost[0]
    dp[1] = cost[1]                             # ? Why it's cost[1]? b/c at any rate it will be minimum [5,10,13]

    for i in range(2,n):
        one_step = dp[i-1] 
        two_step = dp[i-2] 

        dp[i] = cost[i] + min(one_step, two_step)

    return min(dp[n-1], dp[n-2])                # ? Why this...b/c to exit again we can make one step or two step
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

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a title containing multiple words, capitalize each word according to these rules:
# - If a word contains one or two characters, convert the entire word to lowercase.
# - Otherwise, capitalize the first character and convert the remaining characters to lowercase.
#
# Input: "capiTalIze tHe titLe ab"
# Output:
# --------------------------------------------------------------------------------------------
def capitalize(word):
    word_arr = word.split()
    for i,word in enumerate(word_arr):
        if len(word) <= 2:
            word_arr[i] = word.lower()
        else:
            word_arr[i] = word.capitalize()
    return " ".join(word_arr)
print(capitalize("capiTalIze tHe titLe ab"))

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing alternating lowercase letters and digits,
# replace every digit with a character obtained
# by shifting the previous character forward by the digit's value.
#
# For example, if the previous character is a and the digit is 2, the replacement is c.
#
# Input: "a1c1e1"
# Output:
# --------------------------------------------------------------------------------------------
def shift(s):
    s_arr = list(s)
    for i,ch in enumerate(s):
        if ch.isdigit():
            s_arr[i] = chr(ord(s_arr[i-1])+int(s_arr[i]))
    return "".join(s_arr)
print(shift("a1c1e1"))
print(shift("a1c1e2"))

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing lowercase English letters, find the length of the longest substring that:
# 1. Contains all five vowels: a, e, i, o, u.
# 2. Contains the vowels in non-decreasing alphabetical order.
# 3. May contain repeated vowels.
#
# Input: "aeiaaioaaaaeiiiiouuuooaauuaeiu"
# Output:
# --------------------------------------------------------------------------------------------
# Hint :
# Sliding Window
# Valid window if only start with 'a'
# When the current character is smaller than the previous character, your current window is no longer valid.

# * I think this is only if input has all vowels
def longestBeautifulSubstring(word):
    maximum = 0
    current_length = 0
    vowel_count = 0

    for i in range(len(word)):
        if i == 0 or word[i] < word[i - 1]:
            current_length = 1
            vowel_count = 1
        else:
            current_length += 1
            if word[i] > word[i - 1]:
                vowel_count += 1

        if vowel_count == 5:
            maximum = max(maximum, current_length)

    return maximum

print(longestBeautifulSubstring(
    "aeiaaioaaaaeiiiiouuuooaauuaeiu"
))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array of strings,
# return all strings that are a substring of another string in the same array. But not with his own
#
# Input:
# words = ["mass", "as", "hero", "superhero"]
#
# Output:
# --------------------------------------------------------------------------------------------
def operation(words):
    result = []
    for i, sub_word in enumerate(words):
        for j, word in enumerate(words):
            if i == j:
                continue
            if sub_word in word:
                result.append(sub_word)
                break
    return result
print(operation(["mass", "as", "hero", "superhero"]))

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a string containing only a and b,
# return the minimum number of operations required to remove the entire string.
# In one operation, you can remove any palindromic subsequence.
#
# A subsequence does not need to be continuous, but its characters must maintain their original order.
#
# Input: "ababa"
# Output:
# --------------------------------------------------------------------------------------------
# * WRong : I have taken it as a substring..but here is given subsequence
# Empty string → 0 operations
# Entire string is a palindrome → 1 operation
# Not a palindrome → 2 operations
#           WHY ? you can always remove all a characters first and all b characters second. = 2 Operations
def remove_palindrome(s):
    if s == "":                 
        return 0
    if s == s[::-1]:
        return 1
    return 2


print("----------------------13-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a binary string containing only 0 and 1,
# determine whether all the ones appear in a single continuous segment.
#
# Input: "1001"
# Output: False
# --------------------------------------------------------------------------------------------
# Jitne bhi 1 hain sath mein rahna chahiye..
# Hint :
# if zero_found once -- 1 should not found again...
# 111000 or, 000111
# Will not count 0 if 1 not found
def continuous_check(binary):
    found_zero = False
    found_one = False
    for ch in binary:
        if ch == "1":
            if found_zero:          # If after encountering 1; i get 0 return False
                return False
            found_one = True
        elif ch == '0' and found_one:
            found_zero = True
    return True
print(continuous_check("1001"))
print(continuous_check("1100"))
print(continuous_check("0001100"))

print("----------------------14-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Ques done by me...but concept learnt about startswith)
# Problem: Convert a sentence into Goat Latin using these rules:
# 1. If a word starts with a vowel, add "ma" to its end.
# 2. If a word starts with a consonant, move its first character to the end and then add "ma".
# 3. Add one extra "a" for every word according to its position in the sentence.
#
# Input: "I speak Goat Latin"
# Output: "Imaa peaksmaaa  ...."
# --------------------------------------------------------------------------------------------
# * CONCEPT : word.startswith(('word1','word2')) --> For multiple checks give in Tuple
def latin_word(sentence):
    word_arr = sentence.split()
    vowels = "aeiouAEIOU"
  
    for i,word in enumerate(word_arr):
        if word.startswith(tuple(vowels)):
            word_arr[i] = word + "ma" + ("a" * (i + 1))
        else:
            word_arr[i] = word[1:] + word[0] + 'ma' + ("a" * (i + 1))
    return " ".join(word_arr)
print(latin_word("I speak Goat Latin"))

# Note : Also without startswith we can check with word[0]

print("----------------------15-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI (Learnt Dictionary Concept; While-else; Dictionary comprehension)
# Problem: Imagine an alien language in which the English alphabet has a different character ordering.
# You are given a list of words and a string order representing the alien alphabet's order.
# Determine whether the words are sorted according to this new alphabet.
#
# Input:
# words = ["hello", "leetcode"]
# order = "hlabcdefgijkmnopqrstuvwxyz"
#
# Output: True
# --------------------------------------------------------------------------------------------
# Hint : Store each character's position in the alien alphabet.
# * Dictionary concept : if ther first character in two words equal -- continue
# if not match check if it's order is same no need to check for others
#       We don't compare every letter of "apple" with every letter of "banana".
#       We compare a and b.
#       Since a < b, the words are correctly ordered.
def dictionary(words,order):
    rank = {ch:i for i,ch in enumerate(order)}              # Dictionary Comprehension in Python.

    for i in range(len(words)-1):
        word1 = words[i]
        word2 = words[i+1]

        j = 0
        while j < len(word1) and j < len(word2):
            if word1[j] != word2[j]:
                if rank[word1[j]] > rank[word2[j]]:
                    return False
                break
            j += 1
        else:
            if len(word1) > len(word2):
                return False
    return True
    
print(dictionary(["hello", "leetcode"], "hlabcdefgijkmnopqrstuvwxyz"))

# * CONCEPT : Dictionary Comprehension
# Dictionary comprehension is a shorter way to create a dictionary using a single line of code.
# Syntax:
# {key: value for item in iterable}

# * While - else Concept :
# The else block executes when the while loop finishes normally without encountering a break.
# If break executes, the else block is skipped.
# Syntax:
    # while condition:
    #     if some_condition:
    #         break
    # else:
    #     # Runs if the loop finishes without break
    #     pass


print("----------------------16-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: You have a flowerbed represented by an array containing 0 and 1.
# - 0 means an empty position.
# - 1 means a flower is already planted.
# You cannot plant flowers in adjacent positions.
#
# Given an integer n, determine whether you can plant n new flowers without violating this rule.
#
# Input:
# flowerbed = [1, 0, 0, 0, 1]
# n = 1
#
# Output:
# --------------------------------------------------------------------------------------------
# b/w every two ones...how much 0 is there...odd number we can add new...
# * Hint: Instead of counting zeros between 1s, consider checking 
# whether the left and right neighbors of each empty position are also empty.

def newFlowers(bed,n):
    count = 0
    for i in range(len(bed)):
        left_empty = i == 0 or bed[i-1] == 0
        right_empty = i == len(bed)-1 or bed[i+1] == 0
        if bed[i] == 0 and left_empty and right_empty:
            bed[i] = 1
            count += 1
        if count >= n:
            return True
    return False
print(newFlowers([1, 0, 0, 0, 1], 1))

print("----------------------17-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string s and a list of dictionary words,
# find the longest word that can be formed by deleting some characters
# from s without changing the order of the remaining characters.
#
# If multiple words have the same maximum length, return the lexicographically smallest one.
# If no word matches, return an empty string.
#
# Input:
# s = "abpcplea"
#
# dictionary = ["ale", "apple", "monkey", "plea"]
#
# Output: ['apple', 'plea', 'ale'] --> apple
# --------------------------------------------------------------------------------------------
def operation_sindoor(s,words):
    def check(s,word):
        i = 0
        j = 0
        while i < len(s) and j < len(word):
            if s[i] == word[j]:
                j += 1
            i += 1
        return j == len(word)
    max_word = ""
    max_len = 0
    for word in words:
        if check(s,word):
            if len(word) > max_len:
                max_len = len(word)
                max_word = word
            elif len(word) == max_len:
                max_word = min(max_word, word)              # * CHecking lexicographically small one
    return (max_word,max_len)
print(operation_sindoor("abpcplea",["ale", "apple", "monkey", "plea"]))

print("----------------------18-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given a binary string, return the number of non-empty substrings that contain only 1.
# Since the answer can be large, return it modulo: 10^9 + 7
#
# Input:
# s = "0110111"
#
# Output: 9
# --------------------------------------------------------------------------------------------
# No. of all substring with only 1
# If a continuous substring (111) --> can form n(n+1)/2 combinations
#          * Rather than this I am using while loop inside every 1 untill 1 is there...
# First have to find continuous 1 containging length
def non_empty_substring(s):
    counts = 0
    for j,ch in enumerate(s):
        count = 0
        i = j
        while i < len(s) and s[i] == "1":
            count += 1
            i += 1
        if count > 0:
            counts += (count % (10**9 + 7))
    return counts 
print(non_empty_substring("0110111"))
# Good application but too complex

# --------------------------------------------------------------
# Method 2 :
def non_empty_substring(s):
    counts = 0
    streak = 0
    Mod = 10**9 + 7
    for ch in s:
        if ch == "1":
            count += 1
        else:
            count = 0
        counts += (count % (10**9 + 7))
    return counts
print(non_empty_substring("0110111"))  

print("----------------------19-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Learnt .zfill; sequence unpacking)
# Problem: Given a date in the format:
# "20th Oct 2052"
#
# Convert it into:
# "2052-10-20"
#
# The input contains:
# - Day with a suffix (st, nd, rd, or th)
# - Three-letter month
# - Four-digit year
# --------------------------------------------------------------------------------------------
# * CONCEPT : .zfill(width) adds zeros (0) to the left side of a string until it reaches the specified length.
def reform_date(date):
    months = {
        "Jan": "01",
        "Feb": "02",
        "Mar": "03",
        "Apr": "04",
        "May": "05",
        "Jun": "06",
        "Jul": "07",
        "Aug": "08",
        "Sep": "09",
        "Oct": "10",
        "Nov": "11",
        "Dec": "12"
    }
    day,month,year = date.split()           # * Sequence unpacking
    day = day[:-2]                          # Removed the last 2 ch
    day = day.zfill(2)
    return year + "-" + months[month] + "-" + day
print(reform_date("20th Oct 2052"))

print("----------------------20-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI (Binary String,convert binary stirng to integer & reverse)
# Problem: Given two binary strings, return their sum as a binary string.
#
# Input:
# a = "11"
# b = "1"
#
# Output:
# --------------------------------------------------------------------------------------------
# * HINT
# The inputs are strings containing only 0 and 1.
# Perform binary addition, not string concatenation.
# Binary addition means adding numbers represented in base 2.
#
# '11' in binary --> 3 in decimal
# '1' in binary  --> 1 in decimal
#
# Addition: 3 + 1 = 4 (decimal) --> 100 (binary)
#
# The output must also be a binary string: "100".

# * CONCEPT :
# * int(s, 2) converts a binary string to an integer.
# * bin(n) converts an integer to a binary string.
# * [2:] removes the 0b prefix.

def binary_string(a,b):
    num1 = int(a,2)
    num2 = int(b,2)
    total = num1 + num2
    return bin(total)[2:]
print(binary_string("11", '1'))