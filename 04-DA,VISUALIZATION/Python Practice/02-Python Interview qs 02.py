print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Two strings are considered close if we can transform one string into another using these operations:
# 1. Swap any two existing characters.
# 2. Transform all occurrences of one existing character into another existing character, and vice versa.
# Determine whether two strings are close.
#
# Input:
# word1 = "abc"
# word2 = "bca"
#
# Output: False
# --------------------------------------------------------------------------------------------
# Main thing : Choose two characters that already exist in the string and swap them everywhere.
# Elimination Process : We will eliminate all the situations where it will be False, if not then True
def close_string(word1,word2):
    if len(word1) != len(word2):
        return False
    count1 = Counter(word1)
    count2 = Counter(word2)
    if set(word1) != set(word2):
        return False
    if sorted(count1.values()) != sorted(count2.values()):
        return False
    return False

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Remove All Adjacent Duplicates in String
# Problem: Given a string, repeatedly remove pairs of adjacent identical characters until no such pairs remain.
# Return the final string.
#
# Input:  "abbaca"
# Output: 'ca'
# --------------------------------------------------------------------------------------------
# store a stack...and add each character if next character present in last element remove
# Confusion : It will not remove for 3 bbb --> b ==> Correct; b/c we have to remove in pairs only.
def remove_duplicates(s):
    stack = []
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)
print(remove_duplicates("abbaca"))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given two strings, compare them after applying backspace operations.
# The character # represents a backspace, which removes the previous character if one exists.
# Return True if both resulting strings are equal.
#
# Input:
# s = "ab#c"
# t = "ad#c"
#
# Output: true
# --------------------------------------------------------------------------------------------
# Why taken stack --> it will also help for multiple ## for multiple backspace
def backspace_operation(s):
    stack = []
    for ch in s:
        if ch == "#":
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)
print(backspace_operation("ab##c"))
print(backspace_operation("ab#c"))
def compare_after_backspace(s1,s2):
    return backspace_operation(s1) == backspace_operation(s2)
print(compare_after_backspace("ab#c", 'ad#c'))

print("----------------------4-----------------------")
from collections import Counter
# --------------------------------------------------------------------------------------------
# *** VVI (Very Nice Question...)
# Problem: Given a string, rearrange its characters so that no two adjacent characters are the same.
# If such an arrangement is impossible, return an empty string.
#
# Input:  "aab"
# Output: 'aba'
# Input: 'bbba'
# Output: ''
# --------------------------------------------------------------------------------------------
# Process of Elimination :
# At what scenario Adjacent mein lana is not possible at all?
# if freq of any character > len(different characters/2)
# -----------------------------------------------------------------------------------

# ❌  Method 1 : Rearrange so no two adjacent chars are same. "" if impossible.

# STEPS:
# 1. Count freq. If any freq > (n+1)//2  ->  return ""   (impossible)
# 2. left=1, right=2
#    while left < n-1:
#        if s[left] == s[left-1]:
#            move right until s[right] != s[left]
#            swap(s[left], s[right])
#        left += 1
#        if left == right: right += 1

# WHY IT FAILED:
# 1. IndexError: right runs past n-1 (no bounds check)  -> "aabbcc" crashes
# 2. Wrong output: "aaabbbcc" -> "abababcc" (cc stays adjacent)
# 3. Swap is two-sided: moved chars can clash with NEW neighbours,
#    but left/right only go forward -> new conflicts never re-checked
# 4. right is monotonic, never rewinds -> can't detect swap-made clashes

# ------------------------------------------------------------------------------
# * Method 2 : Even Odd Placement
# Fills Even positions first then start filling odd positions
# * Problem : arrangement fails totally
def no_adjacent_character(s):
    freq = Counter(s)
    n = len(s)

    # First Eliminate whether a valid arrangement is possible or not?
    if max(freq.values()) > (n+1)//2 :
        return ""  

    chars = sorted(s, key=lambda x: -freq[x])           # Most Frequent characters first
    result = [""] * n
    i = 0
    for c in chars:
        if i >= n:              # First fill the odd positions then when filled up start again with even
            i = 1
        result[i] = c
        i += 2
    return "".join(result)
print(no_adjacent_character("bbbaaagd"))  # 'bababagd'
print(no_adjacent_character("baa"))       # 'aba'
print(no_adjacent_character("abcdaaa"))   # 'abacada'
print(no_adjacent_character("cczyxcc"))   # 'czcycxc'
print(no_adjacent_character("aab"))       # 'aba'
print(no_adjacent_character("bbba"))      # ''


# ----------------------------------------------------------------
# * Method 3 : Max Heap
# First all the maximum frequency things are being arranged then ...
import heapq
def no_adjacent_character(s):
    freq = Counter(s)
    n = len(s)
    # First Eliminate whether a valid arrangement is possible or not?
    if max(freq.values()) > (n+1)//2 :
        return ""

    maxHeap = [(-count,char) for char,count in freq.items()]        # Max Heap
    heapq.heapify(maxHeap)

    result = []
    prev_count = 0
    prev_char = ""
    while maxHeap:
        count,char = heapq.heappop(maxHeap)
        result.append(char)
        if prev_count < 0 :                         # Push the previously used character
            heapq.heappush(maxHeap, (prev_count, prev_char))
        prev_count = count + 1                      # Decrease curren char's freq..
        prev_char = char
    return "".join(result)

print(no_adjacent_character("bbbaaagd"))  # 'bababagd'
print(no_adjacent_character("baa"))       # 'aba'
print(no_adjacent_character("abcdaaa"))   # 'abacada'
print(no_adjacent_character("cczyxcc"))   # 'czcycxc'
print(no_adjacent_character("aab"))       # 'aba'
print(no_adjacent_character("bbba"))      # ''


print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Not tough ...But Elimination first is easier that's what i know)
# Problem: Given a list of words and a pattern,
# find all words that follow the same character-mapping pattern.
#
# A character in the pattern must consistently map to one character in the word,
# and two different pattern characters cannot map to the same character.
#
# Input:
words = [
    "abc", "deq", "mee", "aqq", "dkd", "ccc"
]

pattern = "abb"
#
# Output:
# --------------------------------------------------------------------------------------------
# Understanding : each character mapping to each character ; One to One Mapping is important from both side
# Iterate through pattern and collect what is giving in word,..

# Method 1 :
# * What I was thinking was --> iterating through each and check each time if it's present --> okay if not add
# if present check again matches or not..
def match_pattern(word,pattern):
    map1 = {}
    map2 = {}
    for a,b in zip(word,pattern):
        if a not in map1:
            map1[a] = b
        else:
            if map1[a] != b:
                return False
        if b not in map2:
            map2[b] = a
        else:
            if map2[b] != a:
                return False
    return True
def find_and_replace_pattern(words, pattern):
    result = []
    for word in words:
        if match_pattern(word,pattern):
            result.append(word)
    return result
print(find_and_replace_pattern(words,pattern))

# ----------------------------------------------------------
# * Method 2 :
# Also same ---> But focusing first on Elimination Conditions...
def match_pattern(word, pattern):
    if len(word) != len(pattern):
        return False
    
    map1 = {}                   # Check mapping from word --> pattern       
    map2 = {}                   # Check mapping from pattern --> word
    for a,b in zip(word, pattern):
        if a in map1 and map1[a] != b:                  # Eliminating the conditions when not possible
            return False
        if b in map2 and map2[b] != a:
            return False

        map1[a] = b
        map2[b] = a
    return True

def find_and_replace_pattern(words, pattern):
    result = []
    for word in words:
        if match_pattern(word,pattern):
            result.append(word)
    return result
print(find_and_replace_pattern(words,pattern))

# METHOD 1: 
# Logic: Maintain two dictionaries to track character mappings from word to pattern and pattern to word.
# If a character already exists, verify that its mapping is consistent.
# Otherwise, create the mapping.

# METHOD 2: 
# Logic: Maintain two dictionaries for one-to-one character mapping.
# Before updating mappings, check whether an existing mapping
# conflicts with the current character pair.
# Return False immediately if either mapping is inconsistent.


print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI 
# Problem: Given an array of characters, compress it using the following rules:
# - Consecutive repeating characters should be replaced by the character followed by its count.
# - If a character appears only once, store only the character.
# - Modify the original array.
# - Return the new length
#
# Input:
chars = [
    'a', 'a', 'b', 'b', 'c', 'c', 'c', 'b', 'b'
]
#
# Output: 6 ['a, '2', 'b', '2', 'c', '3']
# --------------------------------------------------------------------------------------------
# Method 1 : BruteForce
def compress_array(chars):
    result = []
    chars_count = {}
    prev_chr = None
    for char in chars:
        if char != prev_chr:
            chars_count[char] = 1
            prev_chr = char
        else:
            chars_count[char] += 1

        if chars_count[char] > 1 and char == prev_chr:
            if result[-1].isdigit():
                result.pop()
            result.append(str(chars_count[char]))
        else:
            result.append(char)
    return result
print(compress_array([ 'a', 'a', 'b', 'b', 'c', 'c', 'c', 'b', 'b']))
print(compress_array(['a'] * 12))                          # ❌ It should'nt be actually 

# -----------------------------------------------------------------------
# Method 2 : Two Pointer Approach
def compress(chars):
    write = 0                       # Index of chars where i will write the counts
    read = 0                        # Index of chars to check every characters
    while read < len(chars):
        current = chars[read]
        count = 0                   # Current Character count
        while read<len(chars) and chars[read] == current:
            count += 1
            read += 1
        chars[write] = current
        write += 1
        if count > 1:
            # * Split multi-digit counts so each element stays a single character
            # * In Interview it will be asked to keep only one character to each position that's why
            # (e.g., 12 -> '1', '2'). Replace loop with chars[write] = str(count)
            # if multi-character strings are allowed.
            for digit in str(count):
                chars[write] = digit
                write += 1
    return write,chars[:write]

print(compress([ 'a', 'a', 'b', 'b', 'c', 'c', 'c', 'b', 'b']))
print(compress(['a'] * 12))         

# METHOD 1: Brute Force Using Dictionary and Result List
# Logic: Track consecutive character frequencies using a dictionary.
# When a character repeats, update its count and replace the previous
# count in the result list.
# Time: O(n) | Space: O(n)

# METHOD 2: Two Pointers (Read and Write)
# Logic: Use read to traverse consecutive character groups and
# write to modify the original array.
# Count each group, write the character, and write its count
# digit by digit if the count is greater than 1.
# Time: O(n) | Space: O(1)

