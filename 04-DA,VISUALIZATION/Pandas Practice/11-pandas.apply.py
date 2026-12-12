import pandas as pd

# ==================================================
# PANDAS: .apply() AND LAMBDA FUNCTIONS
# ==================================================
# 1. CONCEPT OVERVIEW & SETUP
# What is a Lambda Function?
# - An anonymous, single-line function written as: `lambda x: expression`
# - `x` represents the current element (or row/column) being processed.
#
# What is .apply()?
# - Passes each value in a Series (or each row/column in a DataFrame) into a
#   function and returns the transformed result.
# - `axis=0` (default) -> Column-wise operation (on DataFrames)
# - `axis=1`           -> Row-wise operation (passes each row as a Series)

df = pd.DataFrame({
    "name": ["john", "alice", "bob"],
    "age": [20, 15, 30],
    "email": [
        "john@gmail.com",
        "alice@yahoo.com",
        "bob@gmail.com"
    ]
})
print(df)


# --------------------------------------------------
# 2. APPLYING FUNCTIONS TO A SERIES (df["col"].apply())
# Applies a function to each individual value in a single column (Series).

# Quest : Convert all names to uppercase using lambda?
df["name"] = df["name"].apply(lambda x: x.upper())
                               # `x` takes each string ("john", "alice", "bob")
                               # and converts it to uppercase.

# Quest : Get the character length of each name?
df["name_length"] = df["name"].apply(len)
                               # You can pass built-in functions (like `len`)
                               # directly without writing a `lambda` wrapper.

# Quest : Extract the username before '@' from each email?
df["username"] = df["email"].apply(
    lambda x: x.split("@")[0]  # Splits each email at '@' into a list and
)                              # grabs index 0 (the username).

# Quest : Categorize each person as 'Adult' (18+) or 'Minor'?
df["category"] = df["age"].apply(
    lambda x: "Adult" if x >= 18 else "Minor"
)                              # Ternary if-else expression inside lambda

print(df)

# --------------------------------------------------
# 3. APPLYING FUNCTIONS ACROSS ROWS (df.apply(..., axis=1))
# When called on a full DataFrame with `axis=1`, Pandas passes one entire row
# at a time (as a Series) into the function, letting you combine columns.

# Quest : Combine 'name' and 'age' into a formatted 'details' column?
df["details"] = df.apply(
    lambda row: f"{row['name']} ({row['age']})",
    axis=1                     # axis=1 means row-wise; `row` accesses columns
)                              # by label like a dictionary: row['col_name']

print("\nUpdated DataFrame:")
print(df)

# Quest : Change Name and UserName to Title Case?
cols = ["name", "username"]
df[cols] = df[cols].apply(lambda x: x.str.title())
                                        # If you notice df[cols] --> dataframe
print(df)

# --------------------------------------------------
# 4. KEY TAKEAWAYS & BEST PRACTICES
# - Vectorized `.str` methods (e.g., `df["name"].str.upper()`) are generally
#   faster than `.apply()` for standard string operations.
# - Use `.apply()` when you need custom conditional logic, external functions,
#   or calculations combining multiple columns across a row (`axis=1`).