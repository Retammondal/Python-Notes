import matplotlib.pyplot as plt

# --------------------------------------------------
# 1. PIE CHART (LABELS, AUTOPCT, EXPLODE, COLORS & STARTANGLE)
#
# Common `plt.pie()` Parameters:
# | Parameter  | Purpose                           | Example                         |
# |------------|-----------------------------------|---------------------------------|
# | labels     | Names of slices                   | labels=['A', 'B', 'C']          |
# | autopct    | Displays % (or custom label)      | autopct='%1.1f%%'               |
# | explode    | Pulls slices outward (0=attached) | explode=[0, 0.1, 0]             |
# | colors     | Custom slice colors               | colors=['red', 'blue', 'green'] |
# | startangle | Rotation angle (90 = 12 o'clock)  | startangle=90                   |
#
# `autopct` Format Strings:
# | Format     | Output |
# |------------|--------|
# | "%1.0f%%"  | 25%    |
# | "%1.1f%%"  | 25.0%  |
# | "%1.2f%%"  | 25.00% |
#
# Using a Function (`lambda`) inside `autopct`:
# - Percentage format : autopct=lambda pct: f"{pct:.1f}%"
#     * `pct`  -> Percentage automatically calculated by Matplotlib
#     * `:.1f` -> Rounded to 1 decimal place
#     * `%`    -> Literal percentage symbol
# - Actual values instead of percentages:
#     autopct=lambda pct: f"{pct * sum(values) / 100:.0f}"
#     (Note: float precision can occasionally shift rounded totals by ~1.)

expenses = {
    "Rent": 10000,
    "Food": 5000,
    "Travel": 2000,
    "Shopping": 3000,
    "Other": 2000
}
categories = list(expenses.keys())                      # Dict keys   -> slice labels
amounts    = list(expenses.values())                    # Dict values -> slice sizes
explode    = [0, 0.1, 0, 0, 0.3]                        # Pulls out Food (0.1) & Other (0.3)

plt.pie(
    amounts,
    labels=categories,
    autopct="%1.1f%%",                                # Swap with lambda below for raw values:
    # autopct=lambda pct: f"{pct * sum(amounts) / 100:.0f}",
    explode=explode,
    startangle=45
)
plt.title("Monthly Expense Breakdown")

# Output (% mode)    : Rent 45.5% | Food 22.7% | Travel 9.1% | Shopping 13.6% | Other 9.1%
#                      (Total = 22000; Food slightly pulled out, Other pulled further out)
# Output (value mode): 10000 | 5000 | 2000 | 3000 | 2000


# --------------------------------------------------
# 2. HISTOGRAM (BINS, RANGE, DENSITY, CUMULATIVE & HISTTYPE)
# - Bins are intervals (ranges) used to group numerical data in a histogram.
#   Each bin represents a range of values, and its bar shows how many data
#   points fall within that range (Matplotlib defaults to 10 bins).
# - `density=True` scales bar heights so total area sums to 1 (probability
#   density) instead of raw counts. Omit it for raw counts ("Frequency").
#
# Common `plt.hist()` Parameters:
# | Parameter  | Purpose                                | Example         |
# |------------|----------------------------------------|-----------------|
# | bins       | Number of intervals (groups)           | bins=10         |
# | range      | Limits the data range included         | range=(0, 100)  |
# | density    | Probability density instead of counts  | density=True    |
# | cumulative | Running cumulative frequency/density   | cumulative=True |
# | histtype   | Bar/line style ('bar', 'step', etc.)   | histtype='step' |

marks = [
    25, 32, 35, 38, 42,
    45, 48, 50, 52, 55,
    58, 60, 62, 65, 68,
    70, 75, 80, 85, 90
]

plt.figure()
plt.hist(marks, bins=5, color="skyblue", edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")                                 # Use "Density" if density=True
plt.show()
# Output: 5 touching skyblue bars with black borders across [25, 90]
#         Bin edges  : [25, 38, 51, 64, 77, 90]
#         Raw counts : [3, 5, 5, 4, 3]
#         Cumulative : [3, 8, 13, 17, 20]               (if cumulative=True)
#         Densities  : [0.0115, 0.0192, 0.0192, 0.0154, 0.0115] (if density=True; area = 1.0)