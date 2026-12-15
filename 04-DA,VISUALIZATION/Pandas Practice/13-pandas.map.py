import pandas as pd
import numpy as np

# ==================================================
# PANDAS: VALUE MAPPING WITH .map()
# ==================================================
# 1. CONCEPT OVERVIEW & SYNTAX
# What is .map()?
# - Used for element-wise value substitution or transformation on a Pandas Series.
# - NOTE: .map() works ONLY on a Series (single column), NOT on a full DataFrame
#   (for DataFrame-wide element mapping, Pandas uses .map() in v2.1+ or .applymap()
#   in older versions).
#
# What inputs can .map() accept?
# 1. Dictionary (`dict`)   -> Lookup replacement: `{old_val: new_val}`
# 2. Pandas Series         -> Index-based lookup: `Series` index matches values
# 3. Function (`lambda`/`def`) -> Custom transformation on every single element
#
# Syntax: series.map(arg, na_action=None)


# --------------------------------------------------
# 2. MAPPING USING A DICTIONARY (BASIC LOOKUP)
# Ideal for converting short codes, abbreviations, or categories into full labels.

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan'],
    'Branch': ['CSE', 'ECE', 'ME', 'CSE', 'EE']
}
df = pd.DataFrame(data)

# Quest : Map branch codes (CSE, ECE, ME, EE) to their full branch names?
branch_mapping = {
    'CSE': 'Computer Science',
    'ECE': 'Electronics',
    'ME': 'Mechanical',
    'EE': 'Electrical'
}                              # Dictionary mapping {existing_value: new_value}

df["Branch_Name"] = df["Branch"].map(branch_mapping)
print(df)                      # Replaces every matching code with its full name


# --------------------------------------------------
# 3. THE UNMAPPED VALUE TRAP (NaN BEHAVIOR) & FIXES
# IMPORTANT: When mapping with a dictionary, any value in the column that is
# NOT present as a key in the dictionary automatically becomes `NaN`!

df_extra = pd.DataFrame({
    'Student': ['Amit', 'Priya', 'Vikram'],
    'Branch': ['CSE', 'ECE', 'CIVIL']
})                             # 'CIVIL' is missing from `branch_mapping`

# Quest : What happens when a key is missing from the mapping dictionary?
df_extra["Mapped_Default"] = df_extra["Branch"].map(branch_mapping)
                               # 'CIVIL' turns into NaN because it wasn't found!

# Fix 1: Keep original value if missing using .fillna()
df_extra["Mapped_Keep_Orig"] = (
    df_extra["Branch"].map(branch_mapping).fillna(df_extra["Branch"])
)                              # Fills any unmapped NaN back with original value

# Fix 2: Fill unmapped values with a custom fallback label
df_extra["Mapped_Fallback"] = (
    df_extra["Branch"].map(branch_mapping).fillna("Other Engineering")
)                              # Replaces unmapped entries with a default label

print("\nHandling Unmapped Values:")
print(df_extra)


# --------------------------------------------------
# 4. MAPPING USING A FUNCTION & `na_action='ignore'`
# You can pass a `lambda` or `def` function to .map() to transform each value.
# Setting `na_action='ignore'` skips `NaN` values instead of passing them into
# your function (preventing crashes on missing data).

scores_df = pd.DataFrame({
    'Student': ['Amit', 'Priya', None, 'Sneha'],
    'Marks': [88, 92, np.nan, 76]
})

# Quest : Format student names safely while ignoring missing (NaN/None) entries?
scores_df["Clean_Name"] = scores_df["Student"].map(
    lambda x: f"Student: {x.upper()}",
    na_action='ignore'         # Without na_action='ignore', calling .upper() on
)                              # None/NaN raises an AttributeError!

# Quest : Apply a custom grading function via .map()?
def get_grade(m):
    if m >= 90:
        return "A+"
    elif m >= 80:
        return "A"
    return "B"

scores_df["Grade"] = scores_df["Marks"].map(get_grade, na_action='ignore')
print("\nFunction Mapping with na_action='ignore':")
print(scores_df)               # Row 2 (NaN) stays NaN safely without errors


# --------------------------------------------------
# 5. MAPPING USING ANOTHER PANDAS SERIES (LOOKUP TABLE)
# If your mapping table is already stored as a Pandas Series (where the Index
# holds the keys and values hold the targets), pass it directly into .map().

hod_lookup = pd.Series(
    ['Dr. Sharma', 'Dr. Verma', 'Dr. Rao', 'Dr. Nair'],
    index=['CSE', 'ECE', 'ME', 'EE']
)                              # Index = Branch Code | Values = HOD Name

# Quest : Map the Head of Department (HOD) to each student using a lookup Series?
df["HOD"] = df["Branch"].map(hod_lookup)
print("\nSeries Lookup Mapping:")
print(df)                      # Matches df["Branch"] against hod_lookup.index


# --------------------------------------------------
# 6. .map() vs .replace() vs .apply() — QUICK COMPARISON
#
# | Feature          | .map()                  | .replace()              | .apply()                 |
# |------------------|-------------------------|-------------------------|--------------------------|
# | Works On         | Series only             | Series & DataFrame      | Series & DataFrame       |
# | Accepts          | dict, Series, function  | dict, list, scalar, regex| function only           |
# | Unmapped Values  | Becomes NaN             | Keeps original value    | Becomes NaN(runs function)|
# | Row/Col Access   | Single element at a time| Single element at a time| Full row/col (`axis=1`)  |
# | Best Use Case    | Fast 1-to-1 value lookup| Safe partial replacement| Complex multi-col logic  |