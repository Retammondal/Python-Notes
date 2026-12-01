import pandas as pd

# ==================================================
# PANDAS: DETECTING DUPLICATE ROWS (df.duplicated())
# ==================================================
# 1. THEORY & SYNTAX OVERVIEW
# Purpose:
# - Returns a boolean Series (True/False) indicating whether each row is a
#   duplicate of a previously encountered row.
# - Does NOT modify or remove data on its own — used for inspection, counting,
#   and filtering before cleaning with `df.drop_duplicates()`.
#
# Syntax: df.duplicated(subset=None, keep='first')
#
# Parameters:
# - subset : Column label or list of columns to check. Default `None` checks
#            ALL columns across the entire row.
# - keep   : Determines which occurrence is marked as NOT a duplicate (False):
#     * 'first' (default) : 1st occurrence -> False | Later copies   -> True.
#     * 'last'            : Last occurrence -> False | Earlier copies -> True.
#     * False             : ALL copies of a duplicated row -> True.
#
# NaN Behavior:
# * - Pandas treats two NaN (or None/NaT) values in the same column as EQUAL.


# ==============================================================
print("-----------------------1------------------------")
# 2. BASIC FULL-ROW DUPLICATE CHECK (keep='first')

data = {
    "Student_ID": [101, 102, 103, 101, 104, 102],
    "Name": ["Rahul", "Priya", "Amit", "Rahul", "Sneha", "Priya"],
    "Branch": ["CSE", "IT", "ECE", "CSE", "CSE", "IT"],
    "Marks": [85, 90, 78, 85, 88, 90]
}
df = pd.DataFrame(data)
print(df)

# ----------------------------------------------------------
# Quest : Check which rows are exact duplicates?
print(df.duplicated())         # False = row is new | True = seen before

df["Is-Duplicate"] = df.duplicated()
print(df)                      # Attach boolean flags directly to DataFrame

# ----------------------------------------------------------
# Quest : Count the total number of duplicate rows?
duplicate_count = df["Is-Duplicate"].sum()
print("Duplicates Present :", duplicate_count)
                               # True counts as 1, False counts as 0

# ----------------------------------------------------------
# Quest : Display only the duplicate rows?
print(df[df["Is-Duplicate"]])  # Boolean filtering using the flag column


print("-----------------------2------------------------")
# ====================================================================
# 3. CONTROLLING OCCURRENCES WITH `keep` PARAMETER
# By default, the 2nd occurrence onwards is marked True. Use `keep='last'` to
# mark the 1st occurrence as duplicate, or `keep=False` to flag every copy.

orders = pd.DataFrame({
    "order_id": [101, 102, 101, 103, 102],
    "customer": ["Alice", "Bob", "Alice", "Charlie", "Bob"],
    "amount":   [250, 400, 250, 150, 500]
})                             # Note: order 102 has a different amount in row 4

# ----------------------------------------------------------
# Quest : Check exact full-row duplicates (Default: keep='first')
print(orders.duplicated())     # Row 2 is exact copy of Row 0 -> True
                               # Row 4 differs in 'amount' (500 vs 400) -> False

print("Total exact duplicates:", orders.duplicated().sum())

# ----------------------------------------------------------
# Quest : Mark the 1st occurrence as duplicate instead of the 2nd (keep='last')
print(orders.duplicated(subset=["order_id"], keep="last"))
                               # Keeps the latest entry (False); flags earlier
                               # entries as duplicates (True)

# ----------------------------------------------------------
# Quest : Inspect ALL copies of duplicated records for auditing (keep=False)
all_involved_dups = orders[orders.duplicated(subset=["order_id"], keep=False)]
print(all_involved_dups)       # Useful for debugging before deleting anything

# ----------------------------------------------------------
# Quest : Filter out duplicates while keeping the latest occurrence (~ invert)
clean_orders = orders[~orders.duplicated(subset=["order_id"], keep="last")]
print(clean_orders)            # Equivalent to:
                               # orders.drop_duplicates(subset=["order_id"], keep="last")


print("-----------------------3------------------------")
# ====================================================================
# 4. SUBSET DUPLICATE CHECK (SPECIFIC COLUMNS ONLY)
# Sometimes rows aren't 100% identical across all columns, yet a key column
# like Student_ID is duplicated (which indicates a data integrity error).

# ----------------------------------------------------------
# Quest : Check duplicates on 'order_id' and 'customer' only (ignoring 'amount')
subset_dups = orders.duplicated(subset=["order_id", "customer"], keep="first")
print(subset_dups)

# ----------------------------------------------------------
# Quest : Inspect partial duplicates on specific columns vs the whole row
df_partial = pd.DataFrame({
    "Student_ID": [101, 101, 102, 103, 104],
    "Name": ["Rahul", "Rahul", "Priya", "Amit", "Amit"],
    "Marks": [85, 92, 90, 78, 78]
})
print(df_partial)              # Row 0 & Row 1 share ID 101, but Marks differ
                               # (85 vs 92), so full-row check misses them!

df_partial["Duplicate"] = df_partial.duplicated()
                               # Checks entire row -> All False

df_partial["Duplicate(ID)"] = df_partial.duplicated(subset=["Student_ID"])
                               # Flags Row 1 as True because ID 101 repeats

df_partial["Duplicate(id,name)"] = df_partial.duplicated(
    subset=["Student_ID", "Name"]
)                              # Checks combination of both ID and Name
print(df_partial)


print("-----------------------4------------------------")
# ====================================================================
# 5. UNIQUE VALUES & FREQUENCY COUNTS (.unique(), .nunique(), .value_counts())
# Purpose:
# - `.unique()`       : Returns a NumPy array of distinct values in order of appearance
#                       (includes NaN if present). Works on a Series only.
# - `.nunique()`      : Returns the integer count of distinct values (excludes NaN by default).
# - `.value_counts()` : Returns a Series containing frequency counts of each unique value
#                       in descending order, excluding missing (NA) values by default.
#                       Also works on DataFrames (`df.value_counts()`) to count unique row pairs.
#
# Key Parameters for `.value_counts()`:
# - normalize=True : Returns relative frequencies (proportions / percentages) instead of raw counts.
# - dropna=False   : Includes NaN or None values in the count output.
# - ascending=True : Sorts from least frequent to most frequent.
# - sort=False     : Keeps original data order instead of sorting by frequency.
# - bins=n         : Groups continuous numeric values into `n` intervals (histograms).

cust_df = pd.DataFrame({
    "Customer_ID": [1, 2, 3, 1, 4, 5, 6, 2, 7, 8],
    "Name": ["Rahul", "Priya", "Amit", "Rahul", "Sneha", "Karan", "Neha", "Priya", "Rohan", "Pooja"],
    "City": ["Nagpur", "Mumbai", "Nagpur", "Nagpur", "Pune", "Nagpur", "Mumbai", "Mumbai", "Pune", "Nagpur"]
})

# ----------------------------------------------------------
# Quest : Extract all unique cities and count how many distinct cities exist?
city_series = cust_df["City"]
unique_city = city_series.unique()          # Array of unique cities: ['Nagpur' 'Mumbai' 'Pune']
print("Unique Cities Array :", unique_city)
print("Total Unique Cities :", city_series.nunique())

# ----------------------------------------------------------
# Quest : Count how many customers each city has (without groupby)?
# Note: Method is `.value_counts()` (plural)
print("\nCustomer Count per City:")
print(cust_df["City"].value_counts())

# ----------------------------------------------------------
# Quest : Get percentage share (proportions) of customers per city?
print("\nCity Share (Proportions):")
print(cust_df["City"].value_counts(normalize=True))

# ----------------------------------------------------------
# Quest : Count unique combinations across multiple columns (DataFrame.value_counts)?
print("\nUnique (Customer_ID, Name) Combinations:")
print(cust_df[["Customer_ID", "Name"]].value_counts())