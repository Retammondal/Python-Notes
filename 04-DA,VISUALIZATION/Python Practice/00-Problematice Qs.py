
print("----------------------1-----------------------")
# --------------------------------------------------------------------------------------------
# *** VVI (Doubtful little After hint also not able to do so..)
# Problem: Given a balanced parentheses string, calculate its score using these rules:
# - () has a score of 1.
# - AB has a score of A + B.
# - (A) has a score of 2 x A.
#
# Input:
# s = "(()(()))"
#
# Output: 6
# "()"       # Score = 1 --> 2 ^ 0
# "(())"     # Score = 2 --> 2 ^ 1
# "((()))"   # Score = 4 --> 2 ^ 2
# "()()"     # Score = 2
# --------------------------------------------------------------------------------------------
# HINT :
# When you see (, you are starting a new group.
# When you see ), you are finishing that group.
# When you finish a group, calculate its score and add it to the score of the surrounding group.

def decode(s):
    score = 0
    curr_depth = 0
    for i,ch in enumerate(s):
        if ch == "(":
            curr_depth += 1         # ( → Increase depth by 1.
        else:
            curr_depth -= 1         # ) → Decrease depth by 1.
            if s[i-1] == "(":
                score += 2 ** curr_depth
    return score
print(decode("(()(()))"), "HEl")  # 6