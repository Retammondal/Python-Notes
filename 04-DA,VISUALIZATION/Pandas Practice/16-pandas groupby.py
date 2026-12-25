import pandas as pd

# ==================================================
# PANDAS: GROUPBY() & AGGREGATION
# ==================================================
# 1. PURPOSE, CORE CONCEPT (Split - Apply - Combine) & CHEAT SHEET
# - df.groupby() splits a DataFrame into groups based on shared column values,
#   applies an aggregation (sum, mean, count, etc.) independently to each group,
#   and combines the results into a new Series or DataFrame.
#
# Quick Syntax Cheat Sheet:
# - Single col, single agg : df.groupby("col")["value"].sum()
# - Multiple cols          : df.groupby(["col1", "col2"])["value"].sum()
# - Multiple aggs (list)   : df.groupby("col")["value"].agg(["sum", "mean", "max"])
# - Different aggs (dict)  : df.groupby("col").agg({"col1": "mean", "col2": "max"})
# - Named aggregations     : df.groupby("col").agg(New_Name=("col1", "mean"))
# - Flat DataFrame output  : df.groupby("col", as_index=False)["value"].sum()
# - Frequency count        : df["col"].value_counts()
#
# Counting Methods Comparison:
# - count()        : Counts non-null values (includes duplicates, ignores NaN).
# - size()         : Counts total rows per group (includes duplicates AND NaN).
# - nunique()      : Counts unique values (ignores duplicates & NaN by default).
#                    Note: Use `nunique(dropna=False)` to count NaN as unique.
# - value_counts() : Counts occurrences of each unique value (excludes NaN by default).
#
# Common Aggregation Functions:
# | Function   | Purpose                   | Function   | Purpose                   |
# |------------|---------------------------|------------|---------------------------|
# | sum()      | Total                     | count()    | Non-missing count         |
# | mean()     | Average                   | size()     | Total number of rows      |
# | median()   | Middle value              | std()      | Standard deviation        |
# | min()      | Minimum                   | var()      | Variance                  |
# | max()      | Maximum                   | nunique()  | Number of unique values   |

print("-------------------------1------------------------")
# --------------------------------------------------
# 2. BASIC GROUPBY vs MANUAL FILTERING

data = {
    'Student': ['Amit', 'Rahul', 'Priya', 'Sneha', 'Karan', 'Neha'],
    'Branch':  ['CSE',  'ECE',   'CSE',   'ECE',   'MECH',  'CSE'],
    'Marks':   [85,     75,      90,      80,      70,      95]
}
df = pd.DataFrame(data)
print(df)                                               # Displays 6-row student DataFrame

grouped = df.groupby("Branch")
print(grouped)                                          # Returns a lazy DataFrameGroupBy object

# Ques : Total marks per branch?
print(df.groupby("Branch")["Marks"].sum())              # CSE: 270 | ECE: 155 | MECH: 70

# Manual filtering (slow & repetitive)
cse_avg  = df[df["Branch"] == "CSE"]["Marks"].mean()    # 90.0
mech_avg = df[df["Branch"] == "MECH"]["Marks"].mean()   # 70.0
ece_avg  = df[df["Branch"] == "ECE"]["Marks"].mean()    # 77.5
print(cse_avg, ece_avg, mech_avg)                       # Output: 90.0 77.5 70.0

# Shortcut with groupby()
avg_series = df.groupby("Branch")["Marks"].mean()
print(avg_series)                                       # CSE: 90.0 | ECE: 77.5 | MECH: 70.0
print(avg_series["CSE"], avg_series["MECH"], avg_series["ECE"])
                                                        # Output: 90.0 70.0 77.5

# Keep grouping column as a normal column (index becomes 0, 1, 2...)
print(df.groupby("Branch", as_index=False)["Marks"].mean())
                                                        # Returns a flat DataFrame instead of a Series

# Iterating to inspect every group
for branch, group_data in grouped:
    print("Branch:", branch)                            # Prints group key (e.g., 'CSE')
    print(group_data)                                   # Prints sub-DataFrame for that branch
    print("--------------------")

print("-------------------------3------------------------")
# --------------------------------------------------
# 3. DEPARTMENT SALARY AGGREGATIONS

emp_data = {
    'Employee':   ['Amit', 'Rahul', 'Priya', 'Sneha', 'Karan', 'Neha'],
    'Department': ['IT',   'HR',    'IT',    'HR',    'Finance', 'Finance'],
    'Salary':     [50000,  40000,   70000,   60000,   45000,   55000]
}
emp_df = pd.DataFrame(emp_data)

print(emp_df.groupby("Department")["Salary"].mean())    # Finance: 50000 | HR: 50000 | IT: 60000
print(emp_df.groupby("Department")["Salary"].sum())     # Finance: 100000 | HR: 100000 | IT: 120000
print(emp_df.groupby("Department")["Salary"].count())   # Finance: 2 | HR: 2 | IT: 2

print("-------------------------4------------------------")
# --------------------------------------------------
# 4. count() vs size() vs agg() WITH MISSING VALUES (NaN / None)

nan_data = {
    'Employee':   ['Amit', 'Rahul', 'Raj', 'Sneha', 'Karan'],
    'Department': ['IT',   'IT',    'HR',  'HR',    'IT'],
    'Salary':     [50000,  None,    60000, None,    45000]
}
nan_df = pd.DataFrame(nan_data)

print(nan_df.groupby("Department")["Salary"].count())   # HR: 1 | IT: 2  (skips None/NaN)
print(nan_df.groupby("Department").size())              # HR: 2 | IT: 3  (includes None/NaN)

print(nan_df.groupby("Department")["Salary"].agg(["max", "min"]))
                                                        # Multiple aggregations at once using .agg()

print("-------------------------5------------------------")
# --------------------------------------------------
# 5. MULTI-COLUMN GROUPBY & ORDERING (Department & Gender)
# Does column order matter in groupby()?
#   - For the groups & values themselves -> NO (same combinations & math).
#   - For the MultiIndex level hierarchy & sort order -> YES!
#     * `["Gender", "Department"]` makes Gender level 0 (outer) -> .loc["Female"] works.
#     * `["Department", "Gender"]` makes Department level 0 (outer) -> .loc["IT"] works.
#   - Unlike SQL's ORDER BY (where column order always changes sort priority),
#     groupby() only uses order for output index hierarchy & default sorting.

data = {
    'Employee':   ['Amit', 'Rahul', 'Priya', 'Sneha',
                   'Karan', 'Neha', 'Rohan', 'Pooja'],
    'Department': ['IT', 'IT', 'HR', 'HR',
                   'IT', 'HR', 'Finance', 'Finance'],
    'Gender':     ['Male', 'Male', 'Female', 'Female',
                   'Male', 'Female', 'Male', 'Female'],
    'Salary':     [50000, 60000, 45000, 55000,
                   70000, 65000, 40000, 50000]
}
df = pd.DataFrame(data)

# Inspecting each (Gender, Department) group
group = df.groupby(["Gender", "Department"])
for key, group_df in group:
    print("Group:", key)                                # Tuple key, e.g., ('Female', 'Finance')
    print(group_df)                                     # Sub-DataFrame for that combination
    print("-------------------------------------")

# Ques : What is the average salary for each Gender and Department combination?
mean_salary = df.groupby(["Gender", "Department"])["Salary"].mean()
print(mean_salary)                                      # Series with 2-level MultiIndex (Gender, Department)
                                                        # 0: (Female, Finance) -> 50000.0
                                                        # 1: (Female, HR)      -> 55000.0
                                                        # 2: (Male,   Finance) -> 40000.0
                                                        # 3: (Male,   IT)      -> 60000.0

# Flattening MultiIndex into regular columns (two equivalent ways)
mean_salary_flat = df.groupby(
    ["Gender", "Department"], as_index=False
)["Salary"].mean()
print(mean_salary_flat)                                 # Returns normal DataFrame (index: 0, 1, 2, 3)
print(mean_salary_flat.iloc[3])                         # Row 3 -> Male, IT, 60000.0

# Ques : What is the max salary for each Gender and Department combination?
print(df.groupby(["Gender", "Department"], as_index=False)["Salary"].max())
                                                        # Method 1: as_index=False keeps flat columns

print(df.groupby(["Gender", "Department"])["Salary"].max().reset_index())
                                                        # Method 2: .reset_index() converts MultiIndex to cols

print("-------------------------6------------------------")
# --------------------------------------------------
# 6. MULTIPLE AGGREGATIONS (.agg()) & SUMMARY (.describe())
# - `.agg(["fn1", "fn2"])` computes multiple stats in a single groupby pass.
# - `.describe()` outputs full summary statistics per group:
#   count, mean, std, min, 25%, 50%, 75%, max.
#   (Note: `std` is NaN for groups containing only 1 row, e.g., Finance/Female.)

# Ques : For every Department and Gender, what is the average and total salary?
print(df.groupby(["Department", "Gender"])["Salary"].agg(["mean", "sum"]).reset_index())
                                                        # Computes mean and sum together as flat columns

# Ques : Show complete statistical summary per Department and Gender?
print(df.groupby(["Department", "Gender"])["Salary"].describe())
                                                        # count, mean, std, min, 25%, 50%, 75%, max per group

print("-------------------------7------------------------")
# --------------------------------------------------
# 7. MULTIINDEX ACCESSING: .loc[] vs .iloc[]
# Grouping by multiple columns creates a hierarchical index (MultiIndex):
#   - Level 0 (outer) : Gender      ('Female', 'Male')
#   - Level 1 (inner) : Department  ('Finance', 'HR', 'IT')
#
# - .loc[]  -> Selects values using index LABELS (level 0 first, or tuples).
# - .iloc[] -> Selects values using integer POSITIONS (ignores index labels).

result = df.groupby(["Gender", "Department"])["Salary"].mean()

# --- .loc[] Label-Based Selection ---
print(result.loc["Female"])                             # All departments for Female (outer level drops,
                                                        # leaving Department as the new index)

# print(result.loc["Finance"])                          # ❌ KeyError: 'Finance' is level 1, not level 0!

print(result.loc[("Female", "Finance")])                # Specific tuple (Gender, Department) -> 50000.0
print(result.loc[("Female", "HR")])                     # Specific tuple -> 55000.0

print(result.loc[[("Female", "HR"), ("Male", "IT")]])   # List of tuples selects multiple combinations

# --- .iloc[] Position-Based Selection ---
print(result.iloc[0])                                   # First entry -> (Female, Finance): 50000.0
print(result.iloc[3])                                   # Fourth entry -> (Male, IT): 60000.0
print(result.iloc[0:2])                                 # First two entries (positions 0 and 1)
print(result.iloc[[0, 2]])                              # Specific positions 0 and 2 (Female/Finance, Male/Finance)

print("-------------------------8------------------------")
# --------------------------------------------------
# 8. COLUMN-SPECIFIC & NAMED AGGREGATIONS (.agg())
# Use a dictionary or keyword arguments inside `.agg()` when different columns
# need different aggregations — or when you want clean, flat column names
# instead of MultiIndex column headers.

data = {
    'Student':    ['Amit', 'Rahul', 'Priya', 'Sneha', 'Karan', 'Neha'],
    'Branch':     ['CSE',  'ECE',   'CSE',   'ECE',   'MECH',  'CSE'],
    'Marks':      [85,     75,      90,      80,      70,      95],
    'Attendance': [90,     80,      95,      85,      75,      98]
}
df = pd.DataFrame(data)

# Ques : Calculate average Marks and average Attendance for each Branch?
print(df.groupby("Branch")[["Marks", "Attendance"]].mean().round(2))
                                                        # [["Marks", "Attendance"]] selects both columns;
                                                        # .mean() averages each | CSE Att: 94.33, ECE: 82.50

print(df.groupby("Branch").agg({
    "Marks": "mean", 
    "Attendance": "mean"
}).round(2))
                                                        # Same output via .agg() dict syntax (best when
                                                        # applying different functions per column)

# Ques : Calculate average Marks and MAX Attendance for each Branch?
print(df.groupby("Branch")[["Marks", "Attendance"]].agg(["mean", "max"]).round(2).reset_index())
                                                        # ❌ Problem: computes BOTH mean & max for BOTH cols,
                                                        # and creates MultiIndex column headers (Marks, mean)

print(df.groupby("Branch").agg({"Marks": "mean", "Attendance": "max"}))
                                                        # ✅ Fix: dict maps each column to its own function
                                                        # CSE: 90.0 / 98 | ECE: 77.5 / 85 | MECH: 70.0 / 75

# Ques : For every Branch, find avg & max Marks, and min & max Attendance?
print(df.groupby("Branch").agg({
    "Marks": ["mean", "max"],
    "Attendance": ["max", "min"]
}))                                                     # Dict of lists applies unique stats per column
                                                        # (still outputs 2-level column headers)

# Ques : Create clean, custom column names with Named Aggregation (NO MultiIndex cols)?
result = df.groupby("Branch").agg(
    Average_Marks=("Marks", "mean"),                    # Syntax: new_col=("source_col", "agg_func")
    Highest_Marks=("Marks", "max"),                     # Gives single-level, readable column headers
    Avg_Attendance=("Attendance", "mean"),              # CSE: 94.33 | ECE: 82.50 | MECH: 75.00
    Total_Students=("Student", "count")                 # CSE: 3 | ECE: 2 | MECH: 1
).round(2)
print(result)                                           # Flat columns ready for reporting/export

print("-------------------------9------------------------")
# --------------------------------------------------
# 9. FREQUENCY COUNTING WITHOUT GROUPBY (.value_counts())
# Quick reminder:
#   - count()        -> Counts non-null values (single number per col/group).
#   - value_counts() -> Counts occurrences of EACH unique value, sorted descending.

# Ques : Count how many students belong to each Branch (default: excludes NaN)?
print(df["Branch"].value_counts())                      # CSE: 3 | ECE: 2 | MECH: 1

# Ques : Include missing values (NaN) in the frequency count?
print(df["Branch"].value_counts(dropna=False))          # Adds NaN count if any missing rows exist

# Ques : Get percentages (as proportions from 0 to 1)?
print(df["Branch"].value_counts(normalize=True))        # CSE: 0.50 | ECE: 0.333... | MECH: 0.166...
                                                        # Multiply by 100 for exact percentage values

# Ques : Count unique combinations across multiple columns?
print(df[["Branch", "Student"]].value_counts())         # Returns MultiIndex Series of (Branch, Student) counts
