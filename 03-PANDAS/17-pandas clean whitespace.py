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


# --------------------------------------------------
# 5. STRIPPING MULTIPLE COLUMNS AT ONCE (MANUAL vs LOOP)
# When multiple string columns have extra spaces, looping over df.columns
# avoids repetitive column-by-column code.

multi_data = {
    "Name": [" Rahul ", " Priya ", " Amit "],
    "City": [" Nagpur ", " Mumbai ", " Pune "],
    "Branch": [" CSE ", " IT ", " ECE "]
}

df = pd.DataFrame(multi_data)
print(df)

# Quest : Multiple columns have extra spaces. How to clean all of them?

# Method 1: Manual (Column by Column)
df_clean = df.copy()           # Copy to avoid modifying original DataFrame
df_clean["Name"] = df["Name"].str.strip()
df_clean["City"] = df["City"].str.strip()
df_clean["Branch"] = df["Branch"].str.strip()
print(df_clean)                # Works, but tedious for large DataFrames

# Method 2: Using a Loop (Scalable Approach)
col_to_clean = df.columns      # Gets all column names as an Index object
print(col_to_clean)

for col in col_to_clean:       # Iterates through every column and strips it
    df[col] = df[col].str.strip()
print(df)


# --------------------------------------------------
# 6. COLLAPSING EXTRA INTERNAL SPACES (split + join)
# .strip() only removes spaces at the start and end — NOT between words.
# Combine .split() and " ".join() to normalize multiple spaces into one.

# Quest : Convert "Rahul       Sharma" into "Rahul Sharma"?
name = "Rahul       Sharma"

update_name = " ".join(name.split())
                               # name.split() breaks text into ['Rahul', 'Sharma']
                               # ignoring all extra whitespace; " ".join() joins
                               # them back with a single space.
print(update_name)             # Output: Rahul Sharma

# --------------------------------------------------
# 7. COLLAPSING INTERNAL SPACES IN PANDAS SERIES
# Apply internal space normalization across an entire DataFrame column using
# either chained .str.split().str.join() or Regular Expressions (.str.replace).

space_data = {
    "Name": [
        "Rahul      Sharma",
        "Priya   Verma",
        "Amit  Kumar"
    ]
}

df = pd.DataFrame(space_data)
print(df)

# Quest : Normalize multiple spaces between words across a Series?
df["Name2"] = df["Name"].str.split().str.join(" ")
                               # Method 1: Splits each string on whitespace into a
                               # list of words, then rejoins with a single space.

df["Name3"] = df["Name"].str.replace(r"\s+", " ", regex=True)
                               # Method 2: regex \s+ (multiple spaces) --> " "
                               # (single space). regex => Regular Expression.
print(df)