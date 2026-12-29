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

print("----------------------21-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI
# Problem: Given two non-negative integers represented as strings, return their product as a string.
# You should not convert the entire input strings directly into integers.
#
# Input:
# num1 = "12"
# num2 = "3"
#
# Output: '36'
# --------------------------------------------------------------------------------------------
# School like multiplication
#      12
#    × 36
#    ----
#      72    (12 × 6)
#     360    (12 × 3, shifted left)
#    ----
#     432
def multiply(num1,num2):
    result = [0] * (len(num1)+len(num2))
    for i,n1 in enumerate(num1[::-1]):
        carry = 0
        for j,n2 in enumerate(num2[::-1]):
            pos = i + j
            mul = (int(n1) * int(n2)) + carry + result[pos]

            result[pos] = mul % 10
            carry = mul // 10
        result[i + len(num2)] += carry
    return "".join(map(str, result[::-1])).lstrip('0')
print(multiply("12","36"))

print("----------------------22-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Learnt dict comprehension; start=1 for starting index 1 rather than 0)
# Problem: Given an array of integers, replace every element with its rank.
#
# Rules:
# - The smallest number gets rank 1.
# - The second-smallest distinct number gets rank 2.
# - Equal numbers must have equal ranks.
# - Ranks should be consecutive.
#
# Input:
# arr = [40, 10, 20, 30]
#
# Output:
# --------------------------------------------------------------------------------------------
def rank(arr):
    sorted_arr = sorted(set(arr))
    rank = {}
    for i,num in enumerate(sorted_arr):
        rank[num] = i + 1

    for i in range(len(arr)):
        arr[i] = rank[arr[i]]
    return arr
print(rank([40, 10, 20, 30]))
print(rank([40, 10, 10, 20, 30]))

# -------------------------------------------------
# Method 2 :
def rank(arr):
    rank_arr = {ch: i for i,ch in enumerate(sorted(set(arr)), start=1)}
    return [rank_arr[num] for num in arr]
print(rank([40, 10, 20, 30]))
print(rank([40, 10, 10, 20, 30]))

print("----------------------23-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a matrix with m rows and n columns, reshape it into a matrix with r rows and c columns.
# The order of elements must remain the same.
# If reshaping is not possible, return the original matrix.
#
# Input:
mat = [
    [1, 2],
    [3, 4]
]
#
# r = 1
# c = 4
#
# Output: [[1,2,3,4]]
# --------------------------------------------------------------------------------------------
def reshape(matrix, r, c):
    row = len(matrix)
    col = len(matrix[0])

    if row * col != r * c:
        return matrix

    update_matrix = []
    curr_row = []
    for i in range(row):
        for j in range(col):
            curr_row.append(matrix[i][j])
            if len(curr_row) == c:
                update_matrix.append(curr_row)
                curr_row = []
    
    return update_matrix
print(reshape(mat,1,4))
print(reshape(mat,4,1))

print("----------------------24-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Ihave done..method 2 implemention also good)
# Problem: Given a binary matrix containing only 0 and 1, perform two operations:
# 1. Reverse every row horizontally.
# 2. Invert every element (0 becomes 1, and 1 becomes 0).
# Return the modified matrix.
#
# Input:
image = [
    [1, 1, 0],
    [1, 0, 1],
    [0, 0, 0]
]

# Output:
# [
#     [1, 0, 0],
#     [0, 1, 0],
#     [1, 1, 1]
# ]
# -------------------------------------------------------------------------------------------
# Method 1 :
def flip(image):
    if not image or not image[0]:
        return image

    row = len(image)
    col = len(image[0])

    for i in range(row):
        image[i].reverse()
        for j in range(col):
            image[i][j] = 1 if image[i][j] == 0 else 0
    return image
image = [
    [1, 1, 0],
    [1, 0, 1],
    [0, 0, 0]
]
print(flip(image))

# -----------------------------------------------------
# Method 2 :
# * BIT : b/w 0 and 1 if want to reverse then just do ^ 1
def flip(image):
    for row in image:
        left = 0
        right = len(row) - 1
        while left <= right:
            if row[left] == row[right]:                      
                row[left] = row[right] = row[left] ^ 1      # * WHY? -- if they are not equal reverse
                                                            # again 0^1 so ultimately they will be same
            left += 1
            right -= 1
    return image
image = [
    [1, 1, 0],
    [1, 0, 1],
    [0, 0, 0]
]
print(flip(image))

print("----------------------25-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI (Method 1 done by me...Method 2 idea is very nice...)
# Problem: You are given a matrix initially filled with zeros.
# You are also given a list of operations. Each operation contains two numbers [ri, ci].
#
# For every operation:
# - Increase all elements in row ri by 1.
# - Increase all elements in column ci by 1.
# Return the total number of cells containing odd values after all operations.
#
# Input:
# m = 2
# n = 3
#
indices = [
    [0, 1],
    [1, 1]
]
#
# output: 6
# --------------------------------------------------------------------------------------------
# Create an m × n matrix filled with zeros.
# Loops one for rows update and one for columns update
def operation_sindoor(m,n,operations):
    matrix = [[0]*n for _ in range(m)]
    odd_count = 0
    for row,col in operations:
        for i in range(n):
            matrix[row][i] += 1
            if matrix[row][i] % 2 != 0:
                odd_count += 1
            else:
                odd_count -= 1
         
        for i in range(m):
            matrix[i][col] += 1
            if matrix[i][col] % 2 != 0:
                odd_count += 1
            else:
                odd_count -= 1
    return odd_count
print(operation_sindoor(2,3,indices))

# ------------------------------------------------------
# * Method 2 :
# LIttle use of brain -- as we are told only to get odd nums count
# all start with zero so rather than creating matrix and checking in all
# You don't need to know the actual values inside the matrix.
# You only need to know whether each row and column has been incremented an odd or even number of times.
def operation_sindoor_fast(m,n,operations):
    row_odd = [0] * m                   # It's kind of represation of row1,row2,...
    col_odd = [0] * n
    for r,c in operations:
        row_odd[r] ^= 1                 # make odd that whole row (1=odd, 0=even)
        col_odd[c] ^= 1
    
    odd_rows = sum(row_odd)
    odd_cols = sum(col_odd)

    even_rows = m - odd_rows
    even_cols = n - odd_cols

    total_odd_count = (odd_rows * even_cols) + (even_rows * odd_cols)
    total_even_count = (odd_rows * odd_cols) + (even_rows * even_cols)
    return total_odd_count, total_even_count
print(operation_sindoor(2,3,indices))   

print("----------------------26-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an integer array, find the index where the absolute difference between:
# - Average of elements from index 0 to i.
# - Average of elements from index i+1 to the end.
# is minimum.
# Use integer division when calculating averages.
# If the right part is empty, its average is considered zero.
#
# Input:
# nums = [2, 5, 3, 9, 5, 3]
#
# Output:
# --------------------------------------------------------------------------------------------
def average_find(nums):
    if not nums:
        return -1

    left_count = 0
    right_count = len(nums)
    left_sum = 0
    right_sum = sum(nums)
    min_avg = float('inf')
    ans = -1

    for i in range(len(nums)):
        left_count += 1
        left_sum += nums[i]
        right_count -= 1
        right_sum -= nums[i]

        left_avg = left_sum // left_count
        if right_count == 0:
            right_avg = 0
        else:
            right_avg = right_sum // right_count
        
        diff = abs(right_avg - left_avg)
        if diff < min_avg:
            ans = i
            min_avg = diff
    return ans

print(average_find([2, 5, 3, 9, 5, 3]))  # 3
print(average_find([5, 5]))               # 0
print(average_find([0]))                  # 0

# -----------------------------------------------------
# Method 2 :
# Rather than left and right sum we can also check by left sum and rightsum = total-leftsum

print("----------------------27-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an encoded string, decode it using the following mapping:
# 1  -> a
# 2  -> b
# ...
# 9  -> i
#
# 10# -> j
# 11# -> k
# ...
# 26# -> z
#
# Return the decoded string.
#
# Input:
# s = "10#11#12"
#
# Output:
# "jkab"
# --------------------------------------------------------------------------------------------
# If s[i+2] == '#', take 2 digits (s[i:i+2]) and move i by 3.
# Otherwise, take 1 digit (s[i]) and move i by 1.
# ASCII of 'a' = 97
def decode(s):
    result = []
    i = 0
    while i < len(s):
        if i < len(s)-2 and s[i+2] == "#":
            result.append(chr(96+int(s[i:i+2])))
            i += 3
        else:
            result.append(chr(96+int(s[i])))
            i += 1

    return "".join(result)
print(decode("10#11#12"))  # jkab
print(decode("1326#"))     # acz
print(decode("25#"))       # y
print(decode("12"))        # ab

print("----------------------28-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Learnt string.ascii_lowercase)
# Problem: Given a string containing lowercase English letters and ?,
# replace every ? with a lowercase letter such that no two adjacent characters are equal.
#
# Return any valid string.
#
# Input:
# s = "?zs"
#
# Output:
# "azs"
# --------------------------------------------------------------------------------------------
# * CONCEPT : Use string.ascii_lowercase to get all lowercase letters.

import string
def decode(s):
    chars = list(s)
    letters = string.ascii_lowercase
    for i in range(len(s)):
        if chars[i] == "?":
            for ch in letters:
                left = (i > 0 and chars[i-1] == ch)
                right = (i < len(chars)-1 and chars[i+1] == ch)

                if not left and not right:
                    chars[i] = ch
                    break
    return "".join(chars)
print(decode("?zs"))
print(decode("a?bs"))
