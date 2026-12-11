# Data analytics is the process of cleaning, examining, and modeling raw data to spot patterns and support decisions, 
# Data visualization turns those findings into charts, maps, and dashboards so people can grasp them quickly

# Line Plot --> helpful in Trend Analysis
# Bar Plot --> helpful in Comparison
# Pie Chart --> helpful in Contribution
# Scatter Plot --> helpful in Correlation b/w data
# You are given an encoded array and the first original value.

# What is Dataset?
# Dataset is Data stored in a Structured Way/ Tabular Format (Data is collection of information)
# Features --> Column Names ; Records --> Rows

# Types of Data:
# 1. Numerical Data         : Age,salary,marks,temperature,days --> int/float data
# 2. Categorical Data       : Gender,department,city,state
# 3. Data and Time Data     : Date of enrollment, date of joining, date of purchase
# 4. Text Data              : Customer feedback, product review, youtube comments, post

# Data Visualization
# Converting Raw data into Visual way for understanding more better

# ==================================================
# BITWISE XOR: DECODE XORED ARRAY
# ==================================================
# 1. PROBLEM STATEMENT & XOR THEORY
# An encoded array is created using:
#   encoded[i] = original[i] ^ original[i + 1]
#
# Here, `^` (math symbol: ⊕) represents the bitwise XOR (Exclusive OR) operator.
# Given `encoded` and the first element `first` of `original`, recover the
# full `original` array.
#
# Bitwise XOR Truth Table:
#   1 ^ 1 = 0   (Same bits -> 0)
#   0 ^ 0 = 0   (Same bits -> 0)
#   0 ^ 1 = 1   (Different bits -> 1)
#   1 ^ 0 = 1   (Different bits -> 1)
#
# Key Property (Reversible):
#   If `c = a ^ b`, then `a = c ^ b` and `b = c ^ a`.


# --------------------------------------------------
# 2. FORMULA DERIVATION & DRY RUN
# Since:      encoded[i] = original[i] ^ original[i + 1]
# Applying reversibility gives:
#             original[i + 1] = encoded[i] ^ original[i]
#
# Dry Run (encoded = [1, 2, 3], first = 1):
#   original[0] = 1
#   original[1] = 1 ^ 1 = 0
#   original[2] = 2 ^ 0 = 2
#   original[3] = 3 ^ 2 = 1
#   Final Output: [1, 0, 2, 1]


# --------------------------------------------------
# 3. PYTHON IMPLEMENTATION

# Quest : Recover the original array given `encoded` and `first`?
def decode(encode, first):
    original = [first]         # Start original list with the known 1st element

    for num in encode:
        next_original = original[-1] ^ num
                               # original[-1] accesses the latest decoded value;
                               # XORing it with `num` gives the next element

        original.append(next_original)
                               # Append newly decoded element to original list

    return original

encoded = [1, 2, 3]
first = 1
print(decode(encoded, first))  # Output: [1, 0, 2, 1]



print("----------------------2-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given a string containing letters and special characters,
# reverse only the letters. Keep special characters at their original positions.
#
# Input: "a-bC-dEf"
# Output:
# --------------------------------------------------------------------------------------------
# First extract all the letters then reverse it then match and change in each position
# I know this method is complicated but lets try..
def change_position(string):
    new_arr = list(string)
    positions = []
    letters = []

    for i,s in enumerate(new_arr):
        if "a"<= s <= "z" or "A" <= s <= "Z":
            positions.append(i)
            letters.append(s)

    letters.reverse()           # Reverse the letters in position
    for position,letter in zip(positions,letters):
        new_arr[position] = letter
    return "".join(new_arr)
print(change_position("a-bC-dEf"))

# * Method 2 :
# Use two pointers and start from both left and right whenver there is any alphabet just swap
def reverse_only_letters(s):
    chars = list(s)

    left = 0
    right = len(chars)-1

    while left < right:
        if not chars[left].isalpha():
            left += 1
        elif not chars[right].isalpha():
            right -= 1
        else:
            chars[left],chars[right] = chars[right],chars[left]
            left += 1
            right -= 1
    return "".join(chars)
print(reverse_only_letters("a-bC-dEf"))

print("----------------------3-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI (Did Method 1 manually but Method 2 is very good)
# * Sliding window but without tracking in reeal window
# Problem: Given a string, find the length of the longest substring that contains no repeated characters.
#
# Input:  "abcabcbb"
# Output: 3
# --------------------------------------------------------------------------------------------
# Method 1 :
# Sliding Window Approach and check in each sliding if all are present in set
def longest_substring(s):
    seen = set()

    window = ""
    max_len = 0
    for ch in s:
        window += ch
        while len(window) != len(set(window)):
            window = window[1:]
        
        max_len = max(max_len, len(window))
    return max_len
print(longest_substring("abcabcbb"))

# -----------------------------------------------------------------
# * Method 2 :
# Tracing Indices with two pointers rather than real string
# We will not be tracking window in real; we will only track that window's (left:right)
# max_len = right-left+1
def longest_substring(s):
    left = 0                    # Left Indices of Current Window; 
    max_len = 0
    last_seen = {}              # To track is there any duplicate or not
    
    for right,ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1                # if found make the window from next onwards
        last_seen[ch] = right
        max_len = max(max_len, right-left+1)
    return max_len
print(longest_substring("abcabcbb"))

# METHOD 1: Sliding Window Using String and Set
# Logic: Expand the window by adding characters. If duplicates
# exist, remove characters from the beginning until all are unique.
# Time: O(n²) | Space: O(n)

# METHOD 2: Sliding Window Using Last-Seen Indices
# Logic: Store each character's latest index in a dictionary.
# If a duplicate appears inside the current window, move left
# to the index immediately after its previous occurrence.
# Time: O(n) | Space: O(min(n, k))

print("----------------------4-----------------------")
# --------------------------------------------------------------------------------------------
# Problem: Given an array of positive integers and a target sum,
# find the minimum length of a contiguous subarray
# whose sum is greater than or equal to the target.
#
# Return 0 if no such subarray exists.
#
# Input:
# target = 7
# nums = [2, 3, 1, 2, 4, 3]
#
# Output:
# --------------------------------------------------------------------------------------------
# Here we need to track of current window sum also..
def target_sum_subarray(nums,target):
    left = 0
    min_len = float('inf')
    current_sum = 0

    for right,num in enumerate(nums):
        current_sum += num
        while current_sum >= target:
            min_len = min(min_len, right-left+1)
            current_sum -= nums[left]
            left += 1
    return min_len if min_len != float('inf') else 0
print(target_sum_subarray([2, 3, 1, 2, 4, 3], 7))

print("----------------------5-----------------------")
# --------------------------------------------------------------------------------------------
# * VVI
# Problem: Given two strings s and t,
# find the smallest substring of s that contains all characters of t,
# including their frequencies.
# If no such substring exists, return an empty string.
#
# Input:
# s = "ADOBECODEBANC"
# t = "ABC"
#
# Output:
# --------------------------------------------------------------------------------------------
# * In sliding window problems:
# * Check/update answer BEFORE shrinking the window.

# I am creating a function which tracks if all value in freq is present in freq_text
def is_valid(freq_text, freq):
    for ch in freq:
        if freq_text.get(ch, 0) < freq[ch]:
            return False
    return True

def smallest_substring(s,t):
    freq = {}
    for ch in t:
        freq[ch] = freq.get(ch,0) + 1
    print(freq)

    left = 0
    min_len = float('inf')
    min_str = ""
    freq_text = {}

    for right,ch in enumerate(s):
        freq_text[ch] = freq_text.get(ch,0) + 1
        while is_valid(freq_text, freq):
            curr_len = right-left+1                     # * For minimum first check then do the changes in window
            if curr_len < min_len:
                min_len = curr_len
                min_str = s[left:right+1]

            if freq_text[s[left]] > 1:
                freq_text[s[left]] -= 1
            else:
                del freq_text[s[left]]
            left += 1
    return min_len, min_str

print(smallest_substring("ADOBECODEBANC", "ABC"))  # Output: "BANC"
print(smallest_substring("ABC_A_B_C", "ABC"))      # Output: "ABC"