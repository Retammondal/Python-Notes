# ==================================================
# FEATURE ENGINEERING (DERIVING NEW COLUMNS)
# ==================================================
# Feature Engineering : Create new features by using existing data
# Examples:
#   - Firstname, lastname --> Full name
#   - price, quantity     --> total amount

# --------------------------------------------------
# 1. ROW-WISE AGGREGATION WITH .apply(..., axis=1)

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha'],
    'Python_Marks': [80, 95, 60, 75],
    'SQL_Marks': [90, 85, 55, 80]
}
df = pd.DataFrame(data)

# Ques : Create the Total marks, Average Marks?
subjects = ["Python_Marks", "SQL_Marks"]

df["Total_Marks"] = df[subjects].apply(lambda row: row.sum(), axis=1)
                                                        # Sums marks across subject columns for each student

df["Avg_Marks"] = df[subjects].apply(lambda row: row.mean(), axis=1)
                                                        # Calculates mean marks across subject columns per row

# Ques : Find the Percentage Marks?
df["Perc_Marks"] = df["Total_Marks"] / len(subjects)
print(df)                                               # Divides total marks by number of subjects (2)


# --------------------------------------------------
# 2. ARITHMETIC DERIVATION & BINARY CONDITION (np.where)
# Syntax: np.where(condition, value_if_true, value_if_false)

data = {
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Mouse'],
    'MRP': [50000, 20000, 18000, 500]
}
df = pd.DataFrame(data)

# Ques : Give 10% Discount to MRP and get Price?
df["Price"] = df["MRP"] * 90 / 100
print(df)                                               # Vectorized arithmetic calculation on Series

# Ques : Create a New Feature called Result : price >= 20000 : Good else Bad?
df["Result"] = np.where(df["Price"] >= 20000, "Good", "Bad")
print(df)                                               # Fast vectorized if-else conditional column


# --------------------------------------------------
# 3. MULTIPLE CONDITIONS USING NESTED np.where()
# Rules:
#   - Below 2 years : Fresher
#   - 2 to 5 years  : Mid-Level
#   - Above 5 years : Senior

data = {
    'Employee': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan'],
    'Experience': [1, 4, 7, 3, 8]
}
df = pd.DataFrame(data)

# Ques : Categorize employees into Senior, Mid-Level, or Fresher?
df["Category"] = np.where(df["Experience"] >= 5, "Senior",
                    np.where(df["Experience"] >= 2, "Mid-Level", "Fresher"))
print(df)                                               # Nested np.where() handles 3 outcomes, though
                                                        # deeply nested calls get harder to read.


# --------------------------------------------------
# 4. MULTIPLE CONDITIONS USING np.select() (CLEANER APPROACH)
# Rather than using np.where multiple times we can also use np.select()
#
# Syntax: np.select(conditions, choices, default)
#   - conditions -> list of boolean conditions (evaluated top to bottom)
#   - choices    -> list of values to return for each matching condition
#   - default    -> fallback value if no condition matches
#
# Rules:
#   - 85 or above : Excellent
#   - 70 to 84    : Good
#   - 50 to 69    : Average
#   - Below 50    : Needs Improvement

data = {
    'Student': ['Amit', 'Priya', 'Rahul', 'Sneha', 'Karan'],
    'Marks': [92, 75, 45, 60, 85]
}
df = pd.DataFrame(data)

# Ques : Assign performance Verdict based on Marks using np.select()?
conditions = [
    df["Marks"] >= 85,
    df["Marks"] >= 70,
    df["Marks"] >= 50
]                                                       # Order matters: highest threshold checked first

choices = ["Excellent", "Good", "Average"]
                                                        # Maps 1-to-1 with each condition above

df["Verdict"] = np.select(conditions, choices, "Needs Improvement")
print(df)                                               # "Needs Improvement" acts as the default fallback