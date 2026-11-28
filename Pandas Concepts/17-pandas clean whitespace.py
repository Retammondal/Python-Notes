import pandas as pd

# ==================================================
# PANDAS & PYTHON: CLEANING WHITESPACE (.strip)
# ==================================================
# 1. THE WHITESPACE PROBLEM IN PANDAS
# Extra leading or trailing spaces cause identical text values to be treated as
# completely different entries (e.g., 'Karan' != ' Karan '), breaking .unique(),
# grouping, and duplicate checks.

data = {
    "Name": [
        "Rahul",
        " Priya",
        "Amit ",
        " Karan ",
        "Karan"
    ]
}

df = pd.DataFrame(data)
print(df["Name"].unique())     # 'Karan' != ' Karan ' (both appear as unique!)


# --------------------------------------------------
# 2. NATIVE PYTHON STRING STRIPPING (Mentos Zindaagi)
# For standard Python strings, use .strip(), .lstrip(), and .rstrip() directly.

name = '  Aditya   '

ans = name.strip()             # Removes spaces from BOTH left and right ends
print(ans)

print(name.lstrip())           # Strip whitespace from the LEFT side only
print(name.rstrip())           # Strip whitespace from the RIGHT side only


# --------------------------------------------------
# 3. PANDAS SERIES STRIPPING (.str ACCESSOR)
# In Pandas, string methods must be called via the `.str` accessor so they
# apply element-wise across the entire Series.

# Quest : How to remove leading and trailing spaces from the 'Name' column?
# df["Name"] = df["Name"].strip()
                               # ❌ ERROR: .strip() works on a string, NOT on
                               # a Pandas Series directly.

df["Name"] = df["Name"].str.strip()
print(df["Name"].unique())     # ✅ Clean! 'Karan' now appears only once.


# --------------------------------------------------
# 4. ONE-SIDED STRIPPING ON SERIES (.str.lstrip / .str.rstrip)
# Works identically to Python's lstrip() and rstrip() across all rows.

df_test = pd.DataFrame(data)

# Quest : Strip whitespace only from the right side of each name?
df_test["Name"] = df_test["Name"].str.rstrip()
print(df_test["Name"].unique())
                               # Trailing spaces removed ('Amit ' -> 'Amit'),
                               # but leading spaces remain (' Priya', ' Karan')

# df_test["Name"] = df_test["Name"].str.lstrip()
                               # Strips whitespace from the LEFT side only