import pandas as pd
import numpy as np

# ==================================================
# FEATURE ENGINEERING (DERIVING NEW COLUMNS)
# ==================================================
# Feature Engineering : Create new features by using existing data
# Examples:
#   - Firstname, lastname --> Full name
#   - price, quantity     --> total amount


# --------------------------------------------------
# 1. ROW-WISE AGGREGATION WITH .apply(..., axis=1)

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha'],
    'Python_Marks': [80, 95, 60, 75],
    'SQL_Marks': [90, 85, 55, 80]
}
df = pd.DataFrame(data)

# Ques : Create the Total marks, Average Marks?
subjects = ["Python_Marks", "SQL_Marks"]

df["Total_Marks"] = df[subjects].apply(lambda row: row.sum(), axis=1)
                                                        # Sums marks across subject columns for each student

df["Avg_Marks"] = df[subjects].apply(lambda row: row.mean(), axis=1)
                                                        # Calculates mean marks across subject columns per row

# Ques : Find the Percentage Marks?
df["Perc_Marks"] = df["Total_Marks"] / len(subjects)
print(df)                                               # Divides total marks by number of subjects (2)


# --------------------------------------------------
# 2. ARITHMETIC DERIVATION & BINARY CONDITION (np.where)
# Syntax: np.where(condition, value_if_true, value_if_false)

data = {
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Mouse'],
    'MRP': [50000, 20000, 18000, 500]
}
df = pd.DataFrame(data)

# Ques : Give 10% Discount to MRP and get Price?
df["Price"] = df["MRP"] * 90 / 100
print(df)                                               # Vectorized arithmetic calculation on Series

# Ques : Create a New Feature called Result : price >= 20000 : Good else Bad?
df["Result"] = np.where(df["Price"] >= 20000, "Good", "Bad")
print(df)                                               # Fast vectorized if-else conditional column


# --------------------------------------------------
# 3. MULTIPLE CONDITIONS USING NESTED np.where()
# Rules:
#   - Below 2 years : Fresher
#   - 2 to 5 years  : Mid-Level
#   - Above 5 years : Senior

data = {
    'Employee': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan'],
    'Experience': [1, 4, 7, 3, 8]
}
df = pd.DataFrame(data)

# Ques : Categorize employees into Senior, Mid-Level, or Fresher?
df["Category"] = np.where(df["Experience"] >= 5, "Senior",
                    np.where(df["Experience"] >= 2, "Mid-Level", "Fresher"))
print(df)                                               # Nested np.where() handles 3 outcomes, though
                                                        # deeply nested calls get harder to read.


# --------------------------------------------------
# 4. MULTIPLE CONDITIONS USING np.select() (CLEANER APPROACH)
# Rather than using np.where multiple times we can also use np.select()
#
# Syntax: np.select(conditions, choices, default)
#   - conditions -> list of boolean conditions (evaluated top to bottom)
#   - choices    -> list of values to return for each matching condition
#   - default    -> fallback value if no condition matches
#
# Rules:
#   - 85 or above : Excellent
#   - 70 to 84    : Good
#   - 50 to 69    : Average
#   - Below 50    : Needs Improvement

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan'],
    'Marks': [92, 75, 45, 60, 85]
}
df = pd.DataFrame(data)

# Ques : Assign performance Verdict based on Marks using np.select()?
conditions = [
    df["Marks"] >= 85,
    df["Marks"] >= 70,
    df["Marks"] >= 50
]                                                       # Order matters: highest threshold checked first

choices = ["Excellent", "Good", "Average"]
                                                        # Maps 1-to-1 with each condition above

df["Verdict"] = np.select(conditions, choices, "Needs Improvement")
print(df)                                               # "Needs Improvement" acts as the default fallback


# --------------------------------------------------
# 5. CATEGORICAL FEATURES FROM NUMERICAL (apply() vs pd.cut())
# Converting continuous numbers into labeled bins (categories).
#
# Marks range       Category
#   0 - 49          Poor
#  50 - 69          Average
#  70 - 84          Good
#  85 - 100         Excellent

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan', 'Neha'],
    'Marks': [95, 82, 65, 35, 72, 48]
}
df = pd.DataFrame(data)

# Method 1: Custom function with .apply()
# Ques : Categorize student marks using a custom Python function?
def apply_category(mark):
    if mark < 50:
        return "Poor"
    elif mark < 70:
        return "Average"
    elif mark < 85:
        return "Good"
    else:
        return "Excellent"

df["Category"] = df["Marks"].apply(apply_category)      # Passes each value in Marks to apply_category()
print(df)

# Method 2: Binning with pd.cut() (Recommended for numeric ranges)
# Syntax: pd.cut(x, bins, labels=None, right=True, include_lowest=False)
#   - bins           -> list of bin edges (N edges create N - 1 bins)
#   - labels         -> names for each resulting interval (matches bin count)
#   - include_lowest -> makes the 1st interval closed on the left: [low, high]
#                       for remaining intervals (default right=True): (low, high]

# Ques : Bin student marks into Poor, Average, Good, Excellent using pd.cut()?
df["Performance"] = pd.cut(
    df["Marks"],
    bins=[0, 50, 70, 85, 100],                          # Creates 4 intervals: [0,50], (50,70], (70,85], (85,100]
    labels=["Poor", "Average", "Good", "Excellent"],    # 5 bin edges -> 4 labels required
    include_lowest=True                                 # Includes 0 in the 1st interval only;
                                                        # rest remain (lowest, highest] by default
)
print(df)

# Boundary Note:
# With bins=[0, 50, 70, 85, 100] and default right=True, exact marks of
# 50, 70, and 85 land in the LOWER bucket (unlike apply_category's `<` checks).
# To strictly match 0-49, 50-69, 70-84, 85-100 for integer marks:
#   - Keep right=True  -> bins=[0, 49, 69, 84, 100]
#   - Or right=False   -> bins=[0, 50, 70, 85, 101] (last edge must exceed 100)


# --------------------------------------------------
# 6. OPEN-ENDED BINS WITH float('inf') & NaN BEHAVIOR
# Use float('inf') as the upper edge when there is no fixed maximum cap
# (e.g., high spending, salary, or order amounts).
# Note: Any value falling outside the defined bin edges becomes NaN
# (e.g., negative numbers here since the lowest edge is 0).

data = {
    'Customer': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan'],
    'Spending': [500, 2500, 7000, 12000, 1800]
}
df = pd.DataFrame(data)

# Ques : Group customer spending with no upper limit for 'Very High'?
df['Spending_Category'] = pd.cut(
    df['Spending'],
    bins=[0, 1000, 5000, 10000, float('inf')],          # Anything > 10000 (like 12000) goes to 'Very High'
    labels=['Low', 'Medium', 'High', 'Very High'],      # Values < 0 (outside range) become NaN
    include_lowest=True                                 # Includes 0 in the 'Low' bucket: [0, 1000]
)
print(df)