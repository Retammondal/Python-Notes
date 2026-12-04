print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given two non-negative integers as strings,
# add them without converting the complete strings into integer data types.
#
# Input:
# num1 = "987654321"
# num2 = "123456789"
#
# Output: "1111111110"
# --------------------------------------------------------------------------------------------
# ❌ Wrong : IF i convert it into ord() will it work
print(ord("1"))     # 49
print(ord("2"))     # 50
print(chr(99))      # c
print(chr(49)+chr(50))                  # 12
print(int(chr(49))+int(chr(50)))        # 3

# Starting from right and adding just like we do in pen-paper
def addition(num1,num2):
    i = len(num1) - 1
    j = len(num2) - 1

    carry = 0
    result = []

    while i >=0 or j >= 0 or carry:                     # ? why also carry ?
                                                        # if at last i = 0, j=0 carry = 23, then also execute
                                                        # or, we have to add separately this last carry cases..
        digit1 = int(num1[i]) if i>=0 else 0
        digit2 = int(num2[j]) if j>=0 else 0

        total = digit1 + digit2 + carry

        result.append(str(total % 10))        # * 1021 % 10 = 1 (Modulas by 10 --> give last digit)

        carry = total // 10                   # * 1021 // 10 = 102 (True division by 10 --> give rest digit without last)

        i -= 1
        j -= 1
    return "".join(result[::-1])        # join the opposite of result
print(addition("987654321", "123456789"))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Version 1 done by me, Updated Version not by me)
# Problem: A word can be abbreviated by replacing consecutive characters with their count.
#
# For example:
# - internationalization -> i18n
# - apple -> a3e
# Given a word and an abbreviation, check whether the abbreviation is valid.
# Leading zeroes in a numeric abbreviation are not allowed.
#
# Word: "international"
# Abbreviation: "i10l"
#
# output: false
# --------------------------------------------------------------------------------------------
def check_valid(word,abbr):
    len_word = len(word) - 2

    new_word = word[0] + str(len_word) + word[-1]

    return new_word == abbr
print(check_valid("international", "i10l"))
print(check_valid("international", "i11l"))
print(check_valid("apple", "a4"))                   # Should come True

# ------------------------------------------------------------------------
# TO Counter attack the last cases also we have to loop over both and get that
# Idea :
# Walk through word and abbr at the same time using two indices (i for word, j for abbr). 
# Match letters directly, and whenever you hit a digit in abbr, 
# parse the full number and jump i forward by that amount.

def check_valid(word,abbr):
    i = 0
    j = 0
    while i < len(word) and j < len(abbr):
        if abbr[j].isdigit():               # If digit came come to loop
            if abbr[j] == 0:                # Leading zero not allowed
                return False
            
            num = 0
            while j < len(abbr) and abbr[j].isdigit():          # untill the digit is there make it num
                num = num*10 + int(abbr[j])
                j += 1
            i += num
        else:
            if word[i] != abbr[j]:
                return False
            i += 1
            j += 1
    # Both pointers must reach the exact end of their strings
    return i == len(word) and j == len(abbr)
print(check_valid("apple", "a4"))                   # Should come True

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a sentence and two words,
# find the minimum difference between their positions in the sentence.
# Assume both words are present and are different.
#
# Sentence: "the quick brown fox jumps over the lazy dog"
#
# Word 1: "quick"
# Word 2: "fox"
#
# Output: 3-1 = 2
# --------------------------------------------------------------------------------------------
def min_diff(sent,words1,words2):
    words = sent.split()

    positions1 = []
    positions2 = []

    for i in range(len(words)):
        if words[i] == words1:
            positions1.append(i)
        if words[i] == words2:
            positions2.append(i)
    
    minimum = float('inf')
    for i in positions1:
        for j in positions2:
            minimum = min(minimum, abs(i-j))
    return minimum
print(min_diff("the quick brown fox jumps over the lazy dog","quick","fox"))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string, check whether every character appears only once. (Case Sensitive)
#
# Input:  "program"
#
# Output: False
#
# "Aditya"
# output: True
# --------------------------------------------------------------------------------------------
# Method 1 :
# DO By using Frequency 

# MEthod 2 :
# Whenever appear only once type quest -- use Set Concepts
def appear_once(string):
    seen = set()
    for ch in string:
        if ch in seen:
            return False
        seen.add(ch)
    return True
print(appear_once("program"))
print(appear_once("Aditya"))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string,
# reverse the positions of its vowels while keeping all consonants in their original positions.
#
# Input: "Aditya"
# Output:
# --------------------------------------------------------------------------------------------
def vowel_position_reverse(s):
    vowels = ""
    for ch in s:
        if ch in "aeiouAEIOU":
            vowels += ch
    reversed_vowels = vowels[::-1]
    
    i = 0
    updated_word = ""
    for ch in s:
        if ch in "aeiouAEIOU":
            updated_word += reversed_vowels[i]
            i += 1
        else:
            updated_word += ch
    return updated_word
print(vowel_position_reverse("Aditya"))

# -------------------------------------------------------
# Method 2 : 
# Two Pointer -- going from left to right and right to left wherever it be vowel change the position
def vowel_position_reverse(s):
    vowels = "aeiouAEIOU"
    characters = list(s)

    left = 0
    right = len(characters) - 1

    while left < right:                             # IF left=right; they are same no need to swap
        if characters[left] not in vowels:
            left += 1
        elif characters[right] not in vowels:
            right -= 1
        else:                                       # Got 1 vowel from left and 1 vowel from right --> Swap them
            characters[left], characters[right] = characters[right],characters[left]
            left += 1
            right -= 1
    return "".join(characters)
print(vowel_position_reverse("Aditya"))

# METHOD 1: Extract + Reverse + Replace
# Logic: Collect all vowels, reverse them, then replace the
# original vowel positions with the reversed vowels.
# Time: O(n) | Space: O(n)

# METHOD 2: Two Pointers + In-Place Swapping
# Logic: Use left and right pointers. Skip consonants until
# both pointers find vowels, then swap them and move inward.
# Time: O(n) | Space: O(n) for the character list

print("----------------------6-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Good Approach)
# Problem: Find the maximum value of arr[j] - arr[i], where j > i.
# In other words, the second element must appear after the first element.
#
# Input:  [2, 3, 10, 6, 4, 8, 1]
# Output: 10-2 = 8
# --------------------------------------------------------------------------------------------
# Method 1 : We obviously know...loop inside loop

# Method 2 : Take one loop, store the minimum value and take the max difference
# To get the maximum difference lower number should have to be minimum
def max_difference_after(arr):
    minimum = arr[0]                    # Initialize the minimum value to first ele
    max_difference = float('-inf')

    for i in range(1,len(arr)):
        max_difference = max(max_difference, arr[i]-minimum)
        minimum = min(minimum, arr[i])
    return max_difference
print(max_difference_after([2, 3, 10, 6, 4, 8, 1]))

print("----------------------7-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a sentence, arrange its words in increasing order of their length.
# If two words have the same length, maintain their original relative order.
#
# Input:
# "I love learning programming"
#
# Output:
# "I love learning programming"
# --------------------------------------------------------------------------------------------
# Problem : Fails for Duplicate Wordss
# Solution : Rather than dictionary created [] the freq
def arrange_sentence(sent):
    sent_arr = sent.split()
    freq = []
    for word in sent_arr:
        freq.append([word,len(word)])
    sorted_freq = sorted(freq, key=lambda x:x[1])

    result = []
    for word in sorted_freq:
        result.append(word[0])
    return " ".join(result)
print(arrange_sentence("I love learning java programming"))
print(arrange_sentence("I love learning java love programming"))

# ---------------------------------------------------------------------------
def arrange_sentence(sent):
    sent_arr = sent.split()
    sorted_sent_arr = sorted(sent_arr, key=len)             # Shortcut of custom sorting(Directly by length)
    return " ".join(sorted_sent_arr)
print(arrange_sentence("I love learning java programming"))
print(arrange_sentence("I love learning love java programming"))

# METHOD 1: Using Nested Lists + Custom Sorting
# Logic: Store each word with its length, sort by length,
# then extract the words and join them.
# Time: O(n log n) | Space: O(n)

# METHOD 2: Using sorted() + len
# Logic: Directly sort the words using len as the key.
# Python's stable sorting preserves the original order
# of words having equal lengths.
# Time: O(n log n) | Space: O(n)

print("----------------------8-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string in snake_case format, convert it into camelCase.
#
# In camelCase:
# - The first word starts with a lowercase letter.
# - The first letter of every subsequent word becomes uppercase.
# - Underscores are removed.
#
#
# Input:  "my_first_program"
# output:
# --------------------------------------------------------------------------------------------
# Method 1 :
# Assumption : Standard snake_case (_ not appear in end of lead or, no consecutive _)
def convert_camelcase(string):
    updated_word = ""
    i = 0
    while i < len(string):
        if string[i] == "_":
            updated_word += string[i+1].upper()
            i += 2
        else:
            updated_word += string[i]
            i += 1
    return updated_word
    
print(convert_camelcase("my_first_program"))


# Method 2 :
def convert_camelcase(s):
    words = s.split("_")
    result = words[0]
    for word in words[1:]:
        result += word.capitalize()
    return result
print(convert_camelcase("my_first_program"))
print(convert_camelcase("my_first_program_"))
print(convert_camelcase("_my_first_program"))
print(convert_camelcase("my__first_program"))

# METHOD 1: Using While Loop + String Concatenation
# Logic: Traverse each character. When an underscore appears,
# capitalize the next character and skip the underscore.
# Time: O(n) | Space: O(n)

# METHOD 2: Using split() + capitalize()
# Logic: Split the string at underscores. Keep the first word
# unchanged and capitalize the first letter of subsequent words.
# Time: O(n) | Space: O(n)

print("----------------------9-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Done by me, only the punctuation removal part(Using re) NEW CONCEPT)
# Problem: Given a paragraph and a list of banned words,
# find the most frequently occurring word that is not banned.
#
# Ignore uppercase/lowercase differences and punctuation.
#
# Paragraph:
# "Bob hit a ball, the hit BALL flew far after it was hit."
#
# Banned words:
# ["hit"]
#
# Output:
# "ball"
# --------------------------------------------------------------------------------------------
import re
def most_occuring_word(sent):

    freq = {}
    most = 0
    most_word = None
    banned = ['hit']
    sent_arr = re.findall(r"[a-z]+", sent.lower())          # * findall() returns all matches of the regex pattern.
                                                            # *[a-z] -- any lowercase from a to z
                                                            # * + -- repeating lowercase
                                                            # * re.findall ==> returns all matches in array
                                                            # ['bob', 'hit', 'a', ...]

    # print(sent_arr)

    for word in sent_arr:
        if word not in banned:
            freq[word] = freq.get(word,0) + 1
            most = max(most, freq[word])
            if freq[word] == most:
                most_word = word
    return most_word
print(most_occuring_word("Bob hit a ball, the hit BALL flew far after it was hit."))

# ! Problem : Coming in Punctuations..
# SOlution : Use regex...

print("----------------------10-----------------------")
# --------------------------------------------------------------------------------------------
# Given a list of words and a prefix, count how many words start with that prefix.
#
# Input:
# words = ["apple", "application", "banana", "app", "apricot"]
# prefix = "app"
#
# Output:
# --------------------------------------------------------------------------------------------
# Method 1 :
def start_with_prefix(arr,pref):
    result = []
    len_prefix = len(pref)
    for word in arr:
        if word[:len_prefix] == pref:
            result.append(word)
    return result
print(start_with_prefix(["apple", "application", "banana", "app", "apricot"], "app"))

# MEthod 2 :
def start_with_prefix(arr,pref):
    result = []
    len_prefix = len(pref)
    for word in arr:
        if word.startswith(pref):
            result.append(word)
    return result
print(start_with_prefix(["apple", "application", "banana", "app", "apricot"], "app"))

print("----------------------11-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Done myself but learnt New Concepts => zip_longest & map(int,...))
# Problem: Given two software version numbers, compare them and determine which one is greater.
# Version numbers contain numbers separated by dots.
#
# Input:
# version1 = "1.2.10"
# version2 = "1.2.3"
#
# Output: 1
#
# Both versions are considered equal.
#
# Return:
# - 1 if the first version is greater.
# - -1 if the second version is greater.
# - 0 if both are equal.
# --------------------------------------------------------------------------------------------

# Method 1 : Using Zip
# ? Problem : Zip only iterates to shortest one index
# * Solution : zip_longest iterates to longest(fillvalue = filled the non indexed values)
from itertools import zip_longest
def greater_version(ver1,ver2):
    ver1_arr = [int(x) for x in ver1.split(".")]                # Why not change later?
                                                                # To differentiate 2 and 02 also...
    ver2_arr = [int(x) for x in ver2.split(".")]

    # for i,j in zip(ver1_arr,ver2_arr):
    #     if i > j:
    #         return 1
    #     elif i < j:
    #         return -1

    for i,j in zip_longest(ver1_arr, ver2_arr, fillvalue=0):
        if i > j:
            return 1
        elif i < j:
            return -1
    return 0 
        
print(greater_version("1.2.10", "1.2.3"))  # 1
print(greater_version("1.2.10", "1.2.13.1"))  # -1
print(greater_version("1.0", "1.0.0"))  # 0
print(greater_version("1.01", "1.1"))  # 0


# Method 2 :
def greater_version(ver1,ver2):
    ver1_arr = list(map(int, ver1.split(".")))              # * list(map(function, iterable))
                                                            # list(map(int, ["1", "2", "3"]))
                                                            # list(map(str.upper, ["a", "b", "c"]))
    ver2_arr = list(map(int, ver2.split("."))) 

    maximum_len = max(len(ver1_arr), len(ver2_arr))
    ver1_arr += [0] * (maximum_len - len(ver1_arr))
    ver2_arr += [0] * (maximum_len - len(ver2_arr))

    answer = None

    for i in range(maximum_len):
        if ver1_arr[i] > ver2_arr[i]:
            answer = 1
            break
        elif ver1_arr[i] < ver2_arr[i]:
            answer = -1
            break
        answer = 0
    return answer
print(greater_version("1.2.10", "1.2.3"))  # 1
print(greater_version("1.2.10", "1.2.13.1"))  # -1
print(greater_version("1.0", "1.0.0"))  # 0
print(greater_version("1.01", "1.1"))  # 0


# METHOD 1: Using zip_longest()
# Logic: Split versions into integer components, then compare
# corresponding components. Use fillvalue=0 for missing components.
# Time: O(n + m) | Space: O(n + m)

# METHOD 2: Using Manual Padding + zip/Loop
# Logic: Split versions, convert components to integers, pad
# the shorter list with zeros, then compare component by component.
# Time: O(n + m) | Space: O(n + m)

print("----------------------12-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI(Binary Addition Concept)
# Problem: Given two binary numbers in string format,
# add them and return their binary sum as a string.
#
# Do not convert the complete binary strings into decimal integers.
#
# Input:
# a = "1010" --> c
# b = "1011" --> j
#
# Output: 
# --------------------------------------------------------------------------------------------
# * BINARY ADDITION:
#   0 + 0 = 0 → write 0, carry 0
#   1 + 0 = 1 → write 1, carry 0
#   1 + 1 = 2 (10 in binary) → write 0, carry 1
#   1 + 1 + 1 (carry) = 3 (11 in binary) → write 1, carry 1

def binary_add(a,b):
    i = len(a) - 1
    j = len(b) - 1

    carry = 0
    result = []

    while i >= 0 or j >= 0 or carry:
        digit1 = int(a[i]) if i>=0 else 0
        digit2 = int(b[j]) if j>=0 else 0

        total = digit1 + digit2 + carry
        result.append(str(total % 2))       # ? why this? b/c binary can only add 1 or, 0
        carry = total // 2

        i -= 1
        j -= 1
    return "".join(result[::-1])
print(binary_add("1010","1011"))