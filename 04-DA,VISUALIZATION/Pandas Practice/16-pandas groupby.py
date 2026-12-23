import pandas as pd

# ==============================================================================
# PANDAS: GROUPBY() & AGGREGATION
# ==============================================================================
# 1. PURPOSE & CORE CONCEPT (Split - Apply - Combine)
# - df.groupby() splits a DataFrame into groups based on shared column values,
#   applies an aggregation (sum, mean, count, etc.) independently to each group,
#   and combines the results into a new Series or DataFrame.
#
# Quick Syntax Cheat Sheet:
# - Single col, single agg : df.groupby("col")["value"].sum()
# - Multiple cols          : df.groupby(["col1", "col2"])["value"].sum()
# - Multiple aggs          : df.groupby("col")["value"].agg(["sum", "mean", "max"])
# - Flat DataFrame output  : df.groupby("col", as_index=False)["value"].sum()
#
# Counting Methods Comparison:
# - count()   : Counts non-null values (includes duplicates, ignores NaN).
# - size()    : Counts total rows per group (includes duplicates AND NaN).
# - nunique() : Counts unique values (ignores duplicates & NaN by default).
#               Note: Use `nunique(dropna=False)` to count NaN as a unique value.
#
# Common Aggregation Functions:
# +------------+---------------------------+------------+---------------------------+
# | Function   | Purpose                   | Function   | Purpose                   |
# +------------+---------------------------+------------+---------------------------+
# | sum()      | Total                     | count()    | Non-missing count         |
# | mean()     | Average                   | size()     | Total number of rows      |
# | median()   | Middle value              | std()      | Standard deviation        |
# | min()      | Minimum                   | var()      | Variance                  |
# | max()      | Maximum                   | nunique()  | Number of unique values   |
# +------------+---------------------------+------------+---------------------------+
# ==============================================================================


print("-----------------------1------------------------")
# 2. BASIC GROUPBY vs MANUAL FILTERING
data = {
    'Student': ['Amit', 'Rahul', 'Priya', 'Sneha', 'Karan', 'Neha'],
    'Branch':  ['CSE',  'ECE',   'CSE',   'ECE',   'MECH',  'CSE'],
    'Marks':   [85,     75,      90,      80,      70,      95]
}
df = pd.DataFrame(data)
print(df)

grouped = df.groupby("Branch")
print(grouped)                                          # DataFrameGroupBy object

# Total marks per branch
print(df.groupby("Branch")["Marks"].sum())              # CSE: 270 | ECE: 155 | MECH: 70

# Manual filtering (slow & repetitive)
cse_avg  = df[df["Branch"] == "CSE"]["Marks"].mean()
mech_avg = df[df["Branch"] == "MECH"]["Marks"].mean()
ece_avg  = df[df["Branch"] == "ECE"]["Marks"].mean()
print(cse_avg, ece_avg, mech_avg)                       # 90.0 77.5 70.0

# Shortcut with groupby()
avg_series = df.groupby("Branch")["Marks"].mean()
print(avg_series)                                       # CSE: 90.0 | ECE: 77.5 | MECH: 70.0
print(avg_series["CSE"], avg_series["MECH"], avg_series["ECE"])  # 90.0 70.0 77.5

# Keep grouping column as a normal column (index becomes 0, 1, 2...)
print(df.groupby("Branch", as_index=False)["Marks"].mean())

# Iterating to inspect every group
for branch, group_data in grouped:
    print("Branch:", branch)
    print(group_data)
    print("--------------------")


print("-----------------------2------------------------")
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


print("-----------------------3------------------------")
# 4. count() vs size() vs agg() WITH MISSING VALUES (NaN / None)
nan_data = {
    'Employee':   ['Amit', 'Rahul', 'Raj', 'Sneha', 'Karan'],
    'Department': ['IT',   'IT',    'HR',  'HR',    'IT'],
    'Salary':     [50000,  None,    60000, None,    45000]
}
nan_df = pd.DataFrame(nan_data)

print(nan_df.groupby("Department")["Salary"].count())   # HR: 1 | IT: 2  (skips None)
print(nan_df.groupby("Department").size())              # HR: 2 | IT: 3  (includes None)

# Multiple aggregations at once using .agg()
print(nan_df.groupby("Department")["Salary"].agg(["max", "min"]))
