print("---------------------1------------------------")
# --------------------------------------------------------------------------------------------
# ! One Bug fix Pending -- will be done later on
# * VVI (SOlved by me in Harder way...but main Solution still pending)
# Problem: Given three strings s1, s2, and result, determine whether result can be formed
# by interleaving the characters of s1 and s2 while maintaining the original order of characters in both strings.
#
#
# Input:
# s1 = "abc"
# s2 = "def"
# result = "adbcef"
#
#
# Output:
# --------------------------------------------------------------------------------------------
# Meaning :combining all characters from both strings into a single string 
# while keeping the original left-to-right order of characters within each string intact.

# Method 1 :
# Main idea: Walk through s1; pause to consume s2 whenever result doesn't match s1,
# then verify any leftover characters in s2 after s1 finishes.
def result_form(s1, s2, result):
    # Return immediately so result[i] can never go out of bounds
    if len(s1) + len(s2) != len(result):
        return False

    i = 0               # Current index in result (invariant: i == s1Index + s2Index)
    s1Index = 0
    s2Index = 0

    while s1Index < len(s1):
        if s1[s1Index] == result[i]:
            i += 1
            s1Index += 1
        else:
            # s1 didn't match -> consume consecutive matching chars from s2
            matched_s2 = False
            while s2Index < len(s2) and s2[s2Index] == result[i]:
                matched_s2 = True
                i += 1
                s2Index += 1

            # Neither s1 nor s2 matched -> fail immediately (prevents infinite loop)
            if not matched_s2:
                return False

    # s1 finished -> remaining chars in result must match leftover s2
    while s2Index < len(s2):
        if s2[s2Index] == result[i]:
            i += 1
            s2Index += 1
        else:
            return False

    return True
print(result_form("abc", "def", "adbcef"))      # True
print(result_form("abc", "def", "defabc"))      # True
print(result_form("abc", "def", "axbcef"))      # False 
print(result_form("abc", "def", "adbcxy"))      # False 
print(result_form("abc", "def", "adbcefzzz"))   # False 

print(result_form("ab", "ac", "acab"))          # False (shared-character limitation)

# ---------------------------------------------------------------------------------------
# Method 2 :
# Main idea: Walk through result one character at a time; each character must match
# the next unused char of either s1 or s2, advancing whichever pointer matched.
def result_form(s1, s2, result):
    # Equal total length guarantees both strings finish if every char matches
    if len(s1) + len(s2) != len(result):
        return False

    s1Index = 0
    s2Index = 0

    for ch in result:
        if s1Index < len(s1) and s1[s1Index] == ch:
            s1Index += 1
        elif s2Index < len(s2) and s2[s2Index] == ch:
            s2Index += 1
        else:
            # Fits neither s1 nor s2 -> fail early
            return False

    return True

print(result_form("abc", "def", "adbcef"))      # True
print(result_form("abc", "def", "defabc"))      # True
print(result_form("abc", "def", "axbcef"))      # False 
print(result_form("abc", "def", "adbcxy"))      # False 
print(result_form("abc", "def", "adbcefzzz"))   # False 

print(result_form("ab", "ac", "acab"))          # False (shared-character limitation)


# ! Problem : 
# Fails when s1 and s2 share characters that require backtracking
# (e.g., s1="ab", s2="ac", result="acab" -> returns False instead of True).
# ! Solution --> Will happen later on...

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem statement: Given an array of integers and an integer K, find the Kth smallest element.
# Assume K is between 1 and the array length.
#
# Input:
# arr = [7, 10, 4, 3, 20, 15]
# K = 3
#
#
# Output: 7
# --------------------------------------------------------------------------------------------
# Sorting and give that index elemment
def nth_small_element(arr,k):
    arr.sort()
    return arr[k-1]
print(nth_small_element([7, 10, 4, 3, 20, 15],3))

# -----------------------------------------------------
# ! Method : Think of Reduce down the complexity also ...

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# Problem statement: You are given an array representing the number of chocolates in different boxes.
# You need to distribute chocolates to K students, giving every student the same number.
# Each student must receive chocolates from only one box.
# Find the maximum number of chocolates each student can receive.
#
# boxes = [10,20,15], k = 5
# Output : 5
# --------------------------------------------------------------------------------------------
# Understanding : We have total of 45 chocolates -- for equal distribution each must not get > 9
# ! Problem is Each student must get from only one box

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string and a target substring,
# remove every occurrence of the target substring from the original string.
#
# Input:
# String = "daabcbaabcbc"
# Target = "abc"
#
# Output: "dab"
# --------------------------------------------------------------------------------------------
# Problem is substring in string only give value based on first occurance...how to make it or repeating --> while
def remove_occurance(s,t):
    while t in s:
        s = s.replace(t, "")
    return s
print(remove_occurance("daabcbaabcbc", 'abc'))

# Method 2 :
def remove_occurance(s,t):
    s= s.replace(t,"",4)
    return s
print(remove_occurance("daabcbaabcbc", 'abc'))
print("daabcbaabcbc".replace('abc',"",5))


# Python str.replace() - Important Note

# Example:
s = "daabcbaabcbc"

print(s.replace("abc", ""))
# Output: "dababc"

# Why not "dab"?
#
# Python's replace() finds all non-overlapping occurrences
# in the ORIGINAL string and replaces them once.
#
# daabcbaabcbc
# ↓ remove abc at index 2
# dabaabcbc

# ↓ remove abc at index 9 (from original matching)
# dababc
#
# Notice:
# A new "abc" is formed in "dababc"
#
# dababc
#    abc
#
# But replace() does NOT search again after the replacements.
# Therefore the result remains "dababc".


# To repeatedly remove the substring until it no longer exists:

s = "daabcbaabcbc"

while "abc" in s:
    s = s.replace("abc", "", 1)

print(s)

# Step-by-step:
# daabcbaabcbc
# -> dabaabcbc
# -> dababc
# -> dab
#
# Final Output:
# dab

# Key Difference:
#
# s.replace("abc", "")
#     Removes all CURRENT occurrences once.
#
# s.replace("abc", "", 1)
#     Removes only the first occurrence.
#
# while "abc" in s:
#     s = s.replace("abc", "", 1)
#     Re-searches the updated string after every removal,
#     allowing newly formed occurrences to be removed.

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given a sorted array containing
# some numbers from a given range [lower, upper].
#
# Print all missing numbers in that range.
#
# Input:
# arr = [1, 3, 5, 8]
# lower = 1
# upper = 10
#
# Output: 2, 4, 6-7, 9-10
# --------------------------------------------------------------------------------------------
# My thinking : for elem not present in array; append in result
def range_output(arr,lower,upper):
    current = []
    for elem in range(lower,upper+1):
    
    i = lower
    while i<=upper and i not in arr:
        current += i
        i += 1

print(range_output([1, 3, 5, 8],1,10))





arr = [1, 3, 5, 8]

lower = 1
upper = 10

result = []
previous = lower - 1

for num in arr + [upper + 1]:

    if num - previous == 2:
        result.append(str(previous + 1))

    elif num - previous > 2:
        result.append(
            str(previous + 1) + "-" + str(num - 1)
        )

    previous = num

print(", ".join(result))


