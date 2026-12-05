print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: A pangram is a sentence that contains every letter of the English alphabet at least once.
# Check whether the given sentence is a pangram. Ignore uppercase and lowercase differences.
#
# Input:
# "The quick brown fox jumps over the lazy dog"
# Output: true
# --------------------------------------------------------------------------------------------
# Thinking : Either I can do by getting in 'abcdef....' or, get count of each character and check 26 or not

# Method 1 :
def is_pangram(s):
    freq = {}
    for ch in s:
        ch = ch.lower()
        if ch.isalpha():                            # If character is alphabet then only joins
            freq[ch] = freq.get(ch,0) + 1
    return len(freq) == 26
print(is_pangram("The quick brown fox jumps over the lazy dog"))

# * NOTE : Rather than Dictionary as we no need counter here we can add in Set
def is_pangram(s):
    seen = set()
    for ch in s.lower():
        if ch.isalpha():                            # If character is alphabet then only joins
            seen.add(ch)
    return len(seen) == 26
print(is_pangram("The quick brown fox jumps over the lazy dog"))

# -------------------------------------------------------------
# Method 2 : Or, we can directly check ch b/w a and z
def is_pangram(s):
    seen = set()
    for ch in s.lower():
        if 'a' <= ch <= 'z':                            # If character is alphabet then only joins
            seen.add(ch)
    return len(seen) == 26
print(is_pangram("The quick brown fox jumps over the lazy dog"))

print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: You are given an array containing numbers between 0 and N-1.
# Some numbers may be missing, and some positions may contain -1.
#
# Rearrange the array so that if a number x exists, it is placed at index x.
# Keep -1 at positions for missing numbers.
#
# Input:  [2, 0, 6, 1, 3]
# --------------------------------------------------------------------------------------------
# I think to create a [] array where store presence
def rearrange(arr):
    index_arr = [0] * (len(arr))
    for i in range(len(arr)):
        # print(i)
        if i in arr:
            index_arr[i] = i
        else:
            index_arr[i] = -1
    return index_arr
print(rearrange([2, -1, 4, 1, -1]))  # [-1, 1, 2, -1, 4]
print(rearrange([2, 0, -1, 1, -1]))  # [0, 1, 2, -1, -1]
print(rearrange([-1, -1, -1]))  # [-1, -1, -1]

# But More clean we can do it to initialize with directly [-1]
def rearrange(arr):
    index_arr = [-1] * (len(arr))
    for num in arr:
        if num != -1:
            index_arr[num] = num
    return index_arr
print(rearrange([2, -1, 4, 1, -1]))  # [-1, 1, 2, -1, 4]
print(rearrange([2, 0, -1, 1, -1]))  # [0, 1, 2, -1, -1]
print(rearrange([-1, -1, -1]))  # [-1, -1, -1]