# Data analytics is the process of cleaning, examining, and modeling raw data to spot patterns and support decisions, 
# Data visualization turns those findings into charts, maps, and dashboards so people can grasp them quickly

# Line Plot --> helpful in Trend Analysis
# Bar Plot --> helpful in Comparison
# Pie Chart --> helpful in Contribution
# Scatter Plot --> helpful in Correlation b/w data
# You are given an encoded array and the first original value.

# The encoded array is created using:
# encoded[i] = original[i] ^ original[i + 1]

# Here, ^ represents the XOR operation.
# \oplus (⨁): The bitwise XOR (exclusive OR) operator. In Python, this is written as ^
# Recover the original array.
# Input : 
encoded = [1,2,3]
first = 1

# XOR Operation :
# 1^1 = 0
# 0^0 = 0
# 0^1 = 1

# Reversible        : If `c = a ^ b`, then `a = c ^ b` and `b = c ^ a`
# Given:
# encoded[i] = original[i] ^ original[i+1]

# original[i+1] = encoded[i] ^ original[i]

# Example:
# encoded = [1,2,3]
# first = 1

# original[0] = 1

# original[1] = 1 ^ 1 = 0
# original[2] = 2 ^ 0 = 2
# original[3] = 3 ^ 2 = 1

# Output:
# [1,0,2,1]

def decode(encode,first):
    original = [first]
    for num in encode:
        next_original = original[-1] ^ num              # original[-1] means latest one
        original.append(next_original)
    return original
print(decode([1,2,3],1))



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