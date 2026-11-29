print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Not too difficult but my Processes was wrong)
# Problem: Given two strings, # represents a backspace that removes the previous character if one exists.
# Determine whether the final processed strings are equal.
#
# Input:
# s1 = "ab#c"
# s2 = "ad#c"
#
# Output: Yes
# --------------------------------------------------------------------------------------------
# ❌ Method 1 :
# ! Problem : Fails in these cases
# 1. Consecutive # -> STILL NOT SOLVED; gives wrong output
#    (e.g., "ab##c" -> "ac" instead of "c", "ab##" -> "a" instead of "")
# 2. Empty string "" -> Raises IndexError at s1[-1] / s2[-1]
# 3. End case # -> SOLVED by checking s[-1] != "#" (e.g., "ab#" -> "a")
def both_string_equal(s1, s2):
    updated_s1 = ""
    updated_s2 = ""
    for i in range(1,len(s1)):
        if s1[i] == "#" or s1[i-1] == "#":
            continue
        elif s1[i] != "#" :
            updated_s1 += s1[i-1]
    if s1[-1] != "#":
        updated_s1 += s1[-1]

    for i in range(1,len(s2)):
        if s2[i] == "#" or s2[i-1] == "#":
            continue
        elif s2[i] != "#" :
            updated_s2 += s2[i-1]
    if s2[-1] != "#":
        updated_s2 += s2[-1]
        
    return ("Yes" if updated_s1 == updated_s2 else "No", updated_s1, updated_s2)
print(both_string_equal("ab##c", "ad#c"))
print(both_string_equal("ab##", "a"))
print(both_string_equal("ab#", "a"))
print(both_string_equal("#ab#", "a"))

# ------------------------------------------------------------------
# ❌ Method 2 :
# First find the location of # in string slice and remove location and prevoius of location
# ! Problem : 
# 1. Multiple # -> find("#") only removes the first #
#    (e.g., "a#b#c" -> "b#c" instead of "c")
# 2. Leading # -> find("#") is 0, so s[:-1] wraps to the end of the string
#    (e.g., "#ab" -> "#aab" instead of "ab")
# 3. No # (when length > 2) -> find("#") is -1, so s[:-2] + s[0:] duplicates prefix
#    (e.g., "abc" -> "aabc" instead of "abc"; length <= 2 like "a" only works by coincidence)
def both_string_equal(s1, s2):
    hash_loc_s1 = s1.find("#")
    hash_loc_s2 = s2.find("#")

    updated_s1 = s1[:hash_loc_s1-1] + s1[hash_loc_s1+1:]
    updated_s2 = s2[:hash_loc_s2-1] + s2[hash_loc_s2+1:]
    
    return ("Yes" if updated_s1 == updated_s2 else "No", updated_s1, updated_s2)
print(both_string_equal("ab#c", "ad#c"))
print(both_string_equal("ab#", "a"))
print(both_string_equal("#ab", "a"))

# -------------------------------------------------------------------
print("CORRECT ---->")
# Correct Method :
# Create a new String and add string if it's not # and pop if it's #
def process(s):
    result = []
    for ch in s:
        if ch == '#':
            if result:                      # Why this? if result is empty to take on that
                result.pop()
        else:
            result.append(ch)
    return ''.join(result)
def both_string_equal(s1,s2):
    updated_s1 = process(s1)
    updated_s2 = process(s2)
    return ("Yes" if updated_s1 == updated_s2 else "No", updated_s1, updated_s2)
print(both_string_equal("ab#c", "ad#c"))   # ('Yes', 'ac', 'ac')
print(both_string_equal("ab##", "a"))      # ('No', '', 'a')
print(both_string_equal("ab#", "a"))       # ('Yes', 'a', 'a')
print(both_string_equal("#ab#", "a"))      # ('Yes', 'a', 'a')
print(both_string_equal("", "#"))          # ('Yes', '', '')
print(both_string_equal("abc###", ""))     # ('Yes', '', '')


print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Not too hard but good concept of iterating on combined array)
# Problem: Given two sentences, find the words that appear exactly once in one sentence and do not appear 
# in the other sentence. Return the words in the order in which they first appear across the two sentences.
#
# Input:
# sentence1 = "apple banana mango"
# sentence2 = "banana orange apple"
# 
# Output: ['mango', 'orange']
# --------------------------------------------------------------------------------------------
# ❌ Method : Wrong
# ! Problem : i have successfully implied don't appear in other sentence but not appear once
def word_check(sen1,sen2):
    result = []
    sen1_arr = sen1.split()
    sen2_arr = sen2.split()
    for word in sen1_arr:
        if word not in sen2_arr:
            result.append(word)
    for word in sen2_arr:
        if word not in sen1_arr:
            result.append(word)
    return result
print(word_check("apple banana mango", "banana orange apple"))
print(word_check("apple apple banana", "banana orange"))

# ----------------------------------------------------------------
# Correct Method :
def word_check(sen1,sen2):
    result = []
    sen1_arr = sen1.split()
    sen2_arr = sen2.split()

    frequency = {}
    for word in sen1_arr + sen2_arr:                        # By Iterating combine array; it takes two condition 
        frequency[word] = frequency.get(word,0) + 1         # 1. Should not repeat in One sentence
                                                            # 2. Should not present in another sentence
    for word in sen1_arr + sen2_arr:
        if frequency[word] == 1:
            result.append(word)
    return result
print(word_check("apple banana mango", "banana orange apple"))
print(word_check("apple apple banana", "banana orange"))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (I can do it...but good concept used in while not word.startswith)
# Problem: Given a list of strings, find the longest suffix shared by all strings.
# If no common suffix exists, return an empty string.
# Write the Shortest Code
#
# Input:
# ["running", "jogging", "walking"]
#
# Output:
# --------------------------------------------------------------------------------------------
# I will convert this suffix problem to prefix problem
def longest_suffix(arr):
    updated_arr = [word[::-1] for word in arr]
    prefix = updated_arr[0]
    for word in updated_arr[1:]:
        while not word.startswith(prefix):              # Play this loop untill word starts with that prefix
            prefix = prefix[:-1]                        # If it doesn't start with that prefix..remove one word slowly from back
    return prefix[::-1]
print(longest_suffix(["running", "jogging", "walking"]))
    
print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Did on own, but good use of Zip concept)
# Problem: Given two strings of equal length, check whether every character
# in the first string consistently maps to exactly one character in the second string, and vice versa.
#
# Input:
# s1 = "paper"
# s2 = "title"
#
# Output: True
# --------------------------------------------------------------------------------------------
def one_map_check(s1,s2):
    if len(s1) != len(s2):
        return False
    front_dic = {}              # Dictionary mapped from s1 --> s2
    for i in range(len(s1)):
        if s1[i] not in front_dic:
            front_dic[s1[i]] = s2[i]
        elif s1[i] in front_dic:
            if s2[i] != front_dic[s1[i]]:
                return False 
    back_dic = {}
    for i in range(len(s2)):
        if s2[i] not in back_dic:
            back_dic[s2[i]] = s1[i]
        elif s2[i] in back_dic:
            if s1[i] != back_dic[s2[i]]:
                return False 
    return True
print(one_map_check("paper",'tiale'))
print(one_map_check("paper",'title'))

# --------------------------------------------------------
# Method 2 : Cleaner (Using zip concept)
def one_map_check(s1,s2):
    front_dic = {}
    back_dic = {}

    if len(s1) != len(s2):
        return False

    for a,b in zip(s1,s2):                                      # * We can use zip as both are going in same index
        if a in front_dic and front_dic[a] != b:                # to both loops
            return False
            break

        if b in back_dic and back_dic[b] != a:
            return False
            break
        
        front_dic[a] = b
        back_dic[b] = a
    return True

print(one_map_check("paper",'tiale'))
print(one_map_check("paper",'title'))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem statement: Given an array that is a permutation of numbers from 0 to N-1,
# divide it into the maximum number of chunks such that sorting each chunk individually
# and combining them produces the fully sorted array.
#
# Input:
# arr = [1, 0, 2, 3, 4]
#
# --------------------------------------------------------------------------------------------
# ❌ Wrong Thinking:
# I have to only find out the points where it's turning

# arr = [1, 0, 2, 3, 4]
# Output: 4 ([1,0] -- need to sort; [2],[3],[4] they are already sorted so max_chunk so break further)
# arr = [2, 0, 1, 3, 4]
# Output: 3

# ❌ Wrong Thinking:
# What if we do --> if next one is one smaller then add in chunk if not then add in chunk arr
# [1, 0, 2, 3, 4] ==> Here that thinking works
# [2, 0, 1, 3, 4] ==> Here it fails

# ✅ Correct Thinking :
# 0 to N-1 numbers --> It means we are dealing with indices itself 0,1,2,3,4,..
# Current Array window when max value came to its' index we have to make a chunk
def max_chunks(arr):
    max_value = 0
    chunks = 0

    for i in range(len(arr)):
        max_value = max(max_value, arr[i])

        if max_value == i:                  # For an ongoing array when max value came to it's index we should chunk
            chunks += 1
    return chunks
print(max_chunks([1, 0, 2, 3, 4]))