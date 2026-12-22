import pandas as pd

# ==============================================================================
# PANDAS: SORTING, INDEXING, RANKING & TOP-N SELECTION
# ==============================================================================
# 1. KEY METHODS & PARAMETERS OVERVIEW
# - sort_values() : Sort rows by column values.
# - sort_index()  : Sort rows/columns by index labels.
# - rank()        : Assign numerical ranks (1..N) with tie-breaking control.
# - nlargest()    : Return top N rows efficiently without sorting entire DataFrame.
#
# Common Parameters:
# - ascending=True    : Smallest to largest (default) | False = Largest to smallest
# - na_position='last': NaN values last (default)     | 'first' = NaN values first
# - ignore_index=True : Resets resulting index cleanly to 0, 1, 2...
# - drop=True         : In reset_index(drop=True), removes old index instead of
#                       adding it as a new column.
# ==============================================================================

data = {
    'Student':     ['Rahul', 'Priya', 'Amit', 'Sneha', 'Karan', 'Neha'],
    'Branch':      ['CSE',   'ECE',   'CSE',  'IT',    'ECE',   'IT'],
    'Marks':       [85,      65,      92,     75,      55,      88],
    'Attendance':  [90,      85,      95,     80,      70,      92],
    'Study_Hours': [4,       2,       6,      3,       1,       5]
}
df = pd.DataFrame(data)


# ------------------------------------------------------------------------------
# 2. SORTING BY COLUMN VALUES (sort_values)
# ------------------------------------------------------------------------------
# Note: Does NOT modify the original DataFrame unless reassigned or inplace=True.

print(df.sort_values("Marks"))                       # Ascending (default)
print(df.sort_values("Marks", ascending=False))      # Descending

# Sort alphabetically by Student Name and save back
df = df.sort_values("Student")
print(df)

# Reset index cleanly to 0, 1, 2... (drops old scrambled index)
df = df.reset_index(drop=True)
print(df)

# Multi-column sorting + reset index in one step (ignore_index=True)
df = df.sort_values(
    by=["Student", "Marks"],
    ascending=[True, False],
    ignore_index=True
)
print(df)


# ------------------------------------------------------------------------------
# 3. SORTING BY INDEX LABELS (sort_index)
# ------------------------------------------------------------------------------
df.index = [12, 11, 10, 15, 14, 13]                  # Assign custom index
print(df)

df = df.sort_index(ascending=False)                  # Order: 15 -> 14 -> ... -> 10
print(df)


# ------------------------------------------------------------------------------
# 4. RANKING WITH TIE-BREAKING (rank)
# ------------------------------------------------------------------------------
# - method="average" (default) : Mean of tied positions (e.g., 1.0, 2.5, 2.5, 4.0)
# - method="min"               : Competition ranking (1, 2, 2, 4)
# - method="max"               : Tied items get lowest rank in group (1, 3, 3, 4)
# - method="first"             : Earlier occurrence wins tie (1, 2, 3, 4)
# - method="dense"             : No gaps after ties (1, 2, 2, 3)

df["Rank_max"] = df["Marks"].rank(method="max", ascending=False)
df["Rank_first"] = df["Marks"].rank(method="first", ascending=False)
print(df)


# ------------------------------------------------------------------------------
# 5. TOP-N SELECTION: nlargest() vs head() vs dense rank()
# ------------------------------------------------------------------------------
# Key Distinction on Ties:
# - nlargest(n, keep="first") : At most `n` rows; earlier row wins tie.
#                               (NOTE: keep="first" does NOT mean unique values!)
# - nlargest(n, keep="all")   : Includes all ties at cutoff (may exceed `n` rows).
# - rank(method="dense") <= n : Best when you want ALL students within the top `n`
#                               DISTINCT score tiers.

data2 = {
    'Student': ['Rahul', 'Priya', 'Amit', 'Sneha', 'Karan', 'Neha', 'Retam'],
    'Marks':   [85,      65,      92,     75,      55,      88,     92],
}
df2 = pd.DataFrame(data2)

# Method 1: .nlargest()
top_3_nlargest = df2.nlargest(3, "Marks")
print(top_3_nlargest)                                # Amit(92), Retam(92), Neha(88)

# Method 2: .sort_values() + .head()
top_3_head = df2.sort_values("Marks", ascending=False).head(3)
print(top_3_head)                                    # Amit(92), Retam(92), Neha(88)

# Method 3: Dense Ranking (top 3 DISTINCT scores -> includes Rahul(85) too!)
df2["Rank"] = df2["Marks"].rank(method="dense", ascending=False)
top_3_distinct = df2[df2["Rank"] <= 3]
print(top_3_distinct)                                # Ranks 1 (92, 92), 2 (88), 3 (85)
