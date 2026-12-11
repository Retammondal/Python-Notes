import pandas as pd

# ==================================================
# PANDAS: CUSTOMIZING ROW INDICES & COLUMN NAMES
# ==================================================
# 1. SETUP DATAFRAME
# By default, Pandas assigns a numeric index (0, 1, 2, 3...) to every row.

df = pd.DataFrame({
    'Name': ['Aarav', 'Priya', 'Rohan', 'Sneha'],
    'Department': ['Engineering', 'Marketing', 'Sales', 'Engineering'],
    'Salary': [300000, 100000, 200000, 400000]
})
print(df)


# --------------------------------------------------
# 2. CHANGING ROW INDICES MANUALLY (df.index)
# Instead of rewriting the whole DataFrame with index=[...], reassign df.index.
# Note: The new list must match the exact number of rows in the DataFrame.

# Quest : Change the default 0, 1, 2, 3 index to A, B, C, D?
df.index = ["A", "B", "C", "D"]
print(df)

print(df.index)                # Returns the Index object containing all labels


# --------------------------------------------------
# 3. SETTING A COLUMN AS THE INDEX (set_index)

# Quest : What if I want to make the 'Name' column the Index?

# Method 1: Manual assignment (NOT recommended)
df_manual = df.copy()
df_manual.index = df_manual["Name"]
print(df_manual)               # Problem: 'Name' stays duplicated as a regular 
                               # column, so you have to drop it manually.

# Method 2: Using .set_index() (RECOMMENDED)
df_indexed = df.set_index("Name")
print(df_indexed)              # Moves 'Name' out of columns and sets it as the 
                               # Index automatically (returns a new DataFrame).

# Quest : Can we now access Priya's row using her name?
print(df_indexed.loc["Priya"]) # Label-based lookup using the new custom index

# Fixing the extra 'Name' header row created above the index:
df_indexed.index.name = None   # Removes the index label name ('Name') cleanly
print(df_indexed)

# Bonus: Bringing an index back to a regular column
df_reset = df.set_index("Name").reset_index()
print(df_reset)                # Restores default 0, 1, 2... index and moves 
                               # 'Name' back into the columns


# ==================================================
# PANDAS: RENAMING COLUMNS
# ==================================================
# Note: We run both renaming methods below on our original `df` so everything
# executes cleanly without errors.

# --------------------------------------------------
# 1. RENAMING SPECIFIC COLUMNS (.rename)
# Pass a dictionary mapping {'old_name': 'new_name'}. Best when you only want
# to change one or a few column names while keeping the rest untouched.

# Quest : Rename only 'Name' to 'Employee_Name' and 'Salary' to 'Annual_CTC'
df = df.rename(columns={
    'Name': 'Employee_Name',
    'Salary': 'Annual_CTC'
})
print(df)                      # 'Department' stays untouched; returns new DF


# --------------------------------------------------
# 2. RENAMING ALL COLUMNS AT ONCE (df.columns)
# Reassigning df.columns overwrites every column header in order.
# Note: You must pass the exact number of columns (3 columns = 3 names).

# Quest : Rename all columns to 'Emp_Name', 'Dept', and 'CTC'
df.columns = ['Emp_Name', 'Dept', 'CTC']
print(df)                      # Replaces all column headers directly in place