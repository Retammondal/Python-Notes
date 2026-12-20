import pandas as pd
import numpy as np

# ==================================================
# PANDAS: DESCRIPTIVE STATISTICS (MEAN, STD, PERCENTILES, IQR)
# ==================================================
# 1. SETUP STUDENT MARKS DATASET

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan',
                'Neha', 'Rohit', 'Anjali', 'Vikas', 'Pooja'],
    'Maths':   [45, 67, 78, 89, 56, 90, 72, 65, 81, 77],
    'Science': [55, 72, 80, 85, 60, 95, 75, 68, 83, 79],
    'English': [60, 70, 75, 90, 65, 88, 78, 72, 80, 82]
}

df = pd.DataFrame(data)
print(df)                                               # Displays the 10-row student DataFrame


# --------------------------------------------------
# 2. MEAN & MAX (USING axis & numeric_only=True)
# - `axis=0` (default) -> Column-wise summary (per subject)
# - `axis=1`           -> Row-wise summary (per student)
# - `numeric_only=True` automatically skips text/object columns (like 'Student')
#   so mathematical methods don't fail or concatenate strings.

# Ques : Find all students' Maths marks average?
print(df["Maths"].mean())                               # Output: 72.0 (column mean of Maths)

# Ques : Find average marks per subject and per student?
print(df[["Maths", "Science", "English"]].mean(axis=0))
                                                        # Subject-wise average (axis=0 is default)

df["Avg_Marks"] = df[["Maths", "Science", "English"]].mean(axis=1)
                                                        # Student-wise average across the 3 subjects
print(df)                                               # Prints table with new Avg_Marks column

# Using numeric_only=True (selects all numeric columns automatically)
print(df.mean(numeric_only=True))                       # Similar to selecting subject cols, but also
                                                        # includes the derived 'Avg_Marks' column!

df["AVG_MARKS"] = df.mean(numeric_only=True, axis=1)    # Row-wise mean across all numeric columns
                                                        # (includes 'Avg_Marks' since it's numeric)

# Ques : Find max marks for each student (row-wise)?
df["Max_marks"] = df.max(numeric_only=True, axis=1)     # Highest mark scored by each student
print(df)                                               # Shows Max_marks alongside averages

# Ques : Find max marks along each subject (column-wise)?
print(df.max(numeric_only=True))                        # Problem: also prints max of derived columns
                                                        # (Avg_Marks, AVG_MARKS, Max_marks) 😅

print(df[["Maths", "Science", "English"]].max())        # Fix: select only the subject columns

# Ques : Find the student with the highest Maths marks?
highest_Math_Mark = df["Maths"].max()                   # Scalar max value in Maths -> 90
top_student = df[df["Maths"] == highest_Math_Mark]      # Boolean filter matching rows with 90
print(top_student[["Student", "Maths"]])                # Output: Neha (90)


# --------------------------------------------------
# 3. MEDIAN vs MEAN (OUTLIER SENSITIVITY)
# - Mean   : Sum of values / count -> heavily pulled by extreme outliers.
# - Median : Middle value when sorted -> resistant to extreme outliers.

# Proof that Median is resistant to outliers, whereas Mean is pulled strongly:
marks = pd.Series([10, 20, 30, 40, 50])                 # Balanced dataset (no outliers)
mean1 = marks.mean()                                    # 30.0
median1 = marks.median()                                # 30.0

marks = pd.Series([10, 20, 30, 40, 50, 5000])           # Added extreme outlier: 5000
mean2 = marks.mean()                                    # ~858.33 (jumped dramatically!)
median2 = marks.median()                                # 35.0 (average of middle 30 & 40; minimal shift)

print(mean1, median1)                                   # Output: 30.0 30.0
print(mean2, median2)                                   # Output: 858.333... 35.0


# --------------------------------------------------
# 4. MODE (MOST FREQUENT VALUE)
# - `.mode()` returns the most frequently occurring value(s) as a Series
#   (returns multiple entries if there is a tie).
# - Works on BOTH numeric and categorical/string columns.
# - * If No duplicates --> then give whole series back

marks = pd.Series([10, 20, 30, 20, 40, 20, 50])         # 20 appears 3 times; rest appear once
print(marks.mode())                                     # Output: 0    20 (Series)

employees = pd.DataFrame({
    'Name': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan', 'Neha'],
    'Department': [
        'IT', 'HR', 'IT', 'Finance', 'IT', 'HR'
    ]
})

# Ques : Figure out which department has the most employees?
print(employees['Department'].mode())                   # Output: 0    IT (IT=3, HR=2, Finance=1)


# --------------------------------------------------
# 5. VARIANCE (.var()) & STANDARD DEVIATION (.std())
# - Variance measures the average squared distance from the mean.
# - Standard deviation = Square root of Variance (back in original units).
#   * Low std  -> values are tightly clustered near the mean.
#   * High std -> values are widely scattered away from the mean.
# - Note: Pandas `.var()` and `.std()` use sample formula (ddof=1) by default.

class_a = pd.Series([48, 49, 50, 51, 52])               # Mean = 50; tightly packed around 50
class_b = pd.Series([20, 35, 50, 65, 80])               # Mean = 50; widely spread from 20 to 80

# Ques : Find mean, variance, and standard deviation of Class A?
print(class_a.mean())                                   # Output: 50.0
print(class_a.var())                                    # Output: 2.5 (sample variance)
print(class_a.std())                                    # Output: ~1.58 (sqrt(2.5), low spread)

# Ques : Which class has more standard deviation?
print(class_b.std())                                    # Output: ~23.72 (high spread / variable)


# --------------------------------------------------
# 6. COUNTING MISSING & NON-MISSING VALUES
# - `marks.size` counts ALL elements (including NaN/None).
# - `marks.count()` counts ONLY non-missing (valid) values.

marks = pd.Series([50, 60, 70, None, 90])               # None converts to NaN (float64 Series)

# Ques : Count the missing values and non-missing values?
missing_count = np.isnan(marks).sum()                   # Counts NaN -> 1 (safe on numeric Series;
                                                        # use marks.isna().sum() for text/mixed types)
non_missing_count = marks.size - missing_count          # Method 1: total size (5) - missing (1) = 4
non_missing_count = marks.count()                       # Method 2: counts only non-missing values = 4
print(missing_count, non_missing_count)                 # Output: 1 4


# --------------------------------------------------
# 7. RANGE (MAX - MIN)
# - Range measures total spread between the highest and lowest values.
# - Formula: Range = max - min
# - Note: Pandas `.max()` and `.min()` skip NaN values automatically.

# Ques : Calculate the range of marks?
range_math = marks.max() - marks.min()                  # 90.0 - 50.0 = 40.0 (NaN ignored)
print(range_math)                                       # Output: 40.0


# --------------------------------------------------
# 8. PERCENTILES (np.percentile() & .quantile())
# - 90th percentile means 90% of values are equal to or lower than that value.
# - `np.percentile()` takes 0 to 100 | `Series.quantile()` takes 0.0 to 1.0.
# - Both use linear interpolation by default for values between indices.

marks = pd.Series([10, 20, 30, 40, 50, 60, 70, 80])     # 8 sorted values

# Ques : Find the median (50th percentile) using percentile/quantile?
median_percentile = np.percentile(marks, 50)            # NumPy (0-100 scale) -> 45.0
median_percentile = marks.quantile(0.5)                 # Pandas (0.0-1.0 scale) -> 45.0
print(median_percentile)                                # Output: 45.0 (avg of 40 and 50)

# Ques : Calculate the 25th percentile?
print(marks.quantile(0.25))                             # Output: 27.5

# Ques : Calculate 25th, 75th, and 90th percentiles at once?
print(marks.quantile([0.25, 0.75, 0.9]))                # Returns Series: 0.25->27.5, 0.75->62.5, 0.90->73.0


# ==============================================================================
# 9. QUARTILES (Q1, Q2, Q3) & INTERQUARTILE RANGE (IQR)
# ==============================================================================
# - Quartiles divide a sorted dataset into four equal parts (25% each):
#     * Q1 (25th percentile) -> lower quartile
#     * Q2 (50th percentile) -> median
#     * Q3 (75th percentile) -> upper quartile
# - IQR = Q3 - Q1 -> measures the spread of the middle 50% of the data
#   (less sensitive to extreme outliers than Range).

marks = pd.Series([10, 20, 30, 40, 50, 60, 70, 80])

Q1 = marks.quantile(0.25)
Q2 = marks.quantile(0.50)
Q3 = marks.quantile(0.75)

# Quest : How can we do this in one line?
Q1, Q2, Q3 = marks.quantile([0.25, 0.50, 0.75])   # Destructuring Series values
print(Q1, Q2, Q3)                                 # 27.5 45.0 62.5

# Quest : Calculate the Interquartile Range (IQR)?
iqr = Q3 - Q1
print(iqr)                                        # 35.0


# ------------------------------------------------------------------------------
# 10. OUTLIER DETECTION USING IQR (Objective Rule)
# ------------------------------------------------------------------------------
# - An outlier is a value much higher or much lower than most values in a group.
#   e.g., Scores: 10, 12, 14, 15, 500 -> 500 is an outlier.
# - "Much higher/lower" is subjective; IQR converts it into an objective rule:
#     * Lower Bound = Q1 - 1.5 * IQR
#     * Upper Bound = Q3 + 1.5 * IQR
# - Any value outside [Lower Bound, Upper Bound] is flagged as an outlier.

marks = pd.Series([10, 20, 30, 40, 50, 60, 70, 80, 160])

Q1, Q3 = marks.quantile([0.25, 0.75])
iqr = Q3 - Q1
lower = Q1 - (1.5 * iqr)
upper = Q3 + (1.5 * iqr)

print(iqr, lower, upper)                          # 40.0 -30.0 130.0
outliers = marks[(marks < lower) | (marks > upper)]
print(outliers)                                   # 8    160

# ----------------------------------------------------------
# Quest : How many outliers and what are those in salary?
salary = pd.Series([
    20000, 22000, 25000, 27000, 30000,
    32000, 35000, 38000, 40000, 200000
])

q1, q3 = salary.quantile([0.25, 0.75])
iqr = q3 - q1
lower = q1 - (1.5 * iqr)
upper = q3 + (1.5 * iqr)

outliers = salary[(salary < lower) | (salary > upper)]
print(len(outliers))                              # 1
print(outliers)                                   # 9    200000


# ------------------------------------------------------------------------------
# 11. CORRELATION & COVARIANCE
# ------------------------------------------------------------------------------
# - Correlation (.corr()) measures the strength and direction of a linear
#   relationship between two numeric variables (unit-free, range: -1 to +1):
#     * +1 : Perfect positive linear relationship (both rise together)
#     *  0 : No linear relationship (curved/nonlinear pattern may still exist)
#     * -1 : Perfect negative linear relationship (one rises, other drops)
#
# - Covariance (.cov()) measures how two variables change together relative to
#   their averages (means):
#     * +ve : Both increase or decrease together
#     * -ve : Opposite trends (one increases, the other decreases)
#     *  0  : No clear linear co-movement
#
# Correlation vs. Covariance:
# +---------------------------------------------+----------------------------------------------+
# | Correlation                                 | Covariance                                   |
# +---------------------------------------------+----------------------------------------------+
# | 1. Strength + direction of linear relation  | 1. Direction of joint variation only         |
# | 2. Fixed range: -1 to +1                    | 2. No fixed numerical range                  |
# | 3. Unit-free (standardized)                 | 3. Unit depends on units of both variables   |
# +---------------------------------------------+----------------------------------------------+

data = {
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8],
    'Marks':       [35, 40, 50, 55, 65, 70, 80, 90],
    'Sleep_Hours': [8, 7, 8, 6, 7, 6, 5, 5]
}
df = pd.DataFrame(data)

# Pairwise correlation between two columns
corr_study = df["Study_Hours"].corr(df["Marks"])
print(corr_study)                                 # 0.9965... (positive)

corr_sleep = df["Sleep_Hours"].corr(df["Marks"])
print(corr_sleep)                                 # -0.8920... (negative)

# Full correlation matrix across all numeric columns
print(np.round(df.corr(), 2))

# Correlation of one column ("Marks") with all other numeric columns
# df["Marks"].corr()                              # ❌ Wrong (missing 'other' Series)
# df.corr()["Marks"]                              # ✅ Right (picks 'Marks' column Series)
print(np.round(df.corr()["Marks"], 2))

# Full covariance matrix
print(np.round(df.cov(), 2))


import pandas as pd
import numpy as np

# ------------------------------------------------------------------------------
# 12. SUMMARY STATISTICS WITH df.describe()
# ------------------------------------------------------------------------------
# - For NUMERIC columns (default), returns:
#     * count : Number of non-missing values
#     * mean  : Average
#     * std   : Standard deviation
#     * min   : Minimum value
#     * 25%   : First quartile (Q1)
#     * 50%   : Median (Q2)
#     * 75%   : Third quartile (Q3)
#     * max   : Maximum value
#
# - For STRING / CATEGORICAL columns (`include='str'` or `include=['str']`), returns:
#     * count  : Non-null values
#     * unique : Number of distinct values
#     * top    : Most frequent value
#     * freq   : Frequency of the most common value

data = {
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8],
    'Marks':       [35, 40, 50, 55, 65, 70, 80, 90],
    'Sleep_Hours': [8, 7, 8, 6, 7, 6, 5, 5],
    'Name':        ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan', 'Rahul', 'Sneha', 'Karan'],
    'Department':  ['IT', 'HR', 'IT', 'Finance', 'IT', 'IT', 'Finance', 'IT']
}
df = pd.DataFrame(data)

# Default: Numeric columns only (string columns are ignored)
print(np.round(df.describe(), 2))

# Summary for a single column (both produce the same Series)
print(df["Marks"].describe())
print(df.describe()["Marks"])

# Summary for multiple specific columns (both produce the same DataFrame)
print(df[["Marks", "Study_Hours"]].describe())
print(df.describe()[["Marks", "Study_Hours"]])

# ----------------------------------------------------------
# df.describe() on Mixed DataFrames (Numeric + String Columns)
print(df.describe())                          # Numeric columns only (skips strings)
print(df.describe(include='str'))             # String columns only (skips min, max, 25%, etc.)
print(df.describe(include='all'))             # ALL columns (non-applicable stats show as NaN)
