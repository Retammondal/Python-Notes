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