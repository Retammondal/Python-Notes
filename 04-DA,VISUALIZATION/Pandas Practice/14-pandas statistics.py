import pandas as pd
import numpy as np

# ==================================================
# PANDAS: DESCRIPTIVE STATISTICS (MEAN, MAX, MEDIAN, MODE, STD)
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
# 5. STANDARD DEVIATION (.std()) — MEASURING SPREAD
# - Standard deviation measures how spread out values are around the mean.
#   * Low std  -> values are tightly clustered near the mean.
#   * High std -> values are widely scattered away from the mean.
# - Note: Pandas `.std()` computes sample std (ddof=1) by default.

class_a = pd.Series([48, 49, 50, 51, 52])               # Mean = 50; tightly packed around 50
class_b = pd.Series([20, 35, 50, 65, 80])               # Mean = 50; widely spread from 20 to 80

# Ques : Which class has more standard deviation?
print(class_a.std())                                    # Output: ~1.58 (low spread / consistent)
print(class_b.std())                                    # Output: ~23.72 (high spread / variable)